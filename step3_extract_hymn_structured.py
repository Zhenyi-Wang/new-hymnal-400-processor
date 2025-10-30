#!/usr/bin/env python3
"""
赞美诗处理流程 - Step 3: 结构化数据提取

本脚本是赞美诗处理流程的第三步，主要功能包括：
1. 使用OpenAI Vision API从合并后的赞美诗图片中提取结构化数据
2. 利用Pydantic模型进行数据验证和格式化
3. 提取赞美诗的各个组成部分：编号、标题、副标题、韵律、主题、词曲作者、歌词等
4. 支持批量处理和断点续传功能
5. 内置API限流管理器，避免超出API调用限制
6. 提供详细的处理进度和统计信息

提取的数据结构：
- index: 文件名中的数字索引
- hymn_number: 赞美诗编号
- title: 主标题
- subtitle: 副标题
- meter_name: 韵律名称（如C.M., S.M., 8.6.8.6等）
- theme: 主题分类（支持层级结构）
- lyrics_author: 作词作者信息（包含原始格式）
- music_author: 作曲作者信息（包含原始格式）
- lyrics: 格式化的歌词内容（按歌唱顺序，包含副歌重复）
- meta: 处理元数据（API信息、处理时间等）

使用方法：
- python3 step3_extract_hymn_structured.py                 # 批量处理merge目录中的所有图片
- python3 step3_extract_hymn_structured.py 001.png         # 处理单个图片文件
- python3 step3_extract_hymn_structured.py --help          # 显示帮助信息

环境要求：
- 需要设置OPENAI_API_KEY环境变量
- 可选设置OPENAI_BASE_URL、OPENAI_MODEL、OPENAI_RPM_LIMIT等
- 支持.env文件配置
"""

import base64
import os
import sys
import json
import re
import time
from datetime import datetime, timedelta
from pydantic import BaseModel, Field
from openai import OpenAI
from dotenv import load_dotenv
from config import DIRECTORIES, FILE_EXTENSIONS

# API限流管理器
class RateLimiter:
    """API请求限流管理器"""

    def __init__(self, rpm_limit=10):
        self.rpm_limit = rpm_limit  # 每分钟最大请求数
        self.request_times = []  # 记录请求时间
        self.min_interval = 60.0 / rpm_limit  # 最小间隔时间（秒）

    def wait_if_needed(self):
        """如果需要，等待以符合限流要求"""
        current_time = datetime.now()

        # 清理1分钟前的请求记录
        one_minute_ago = current_time - timedelta(minutes=1)
        self.request_times = [req_time for req_time in self.request_times if req_time > one_minute_ago]

        # 检查是否超过RPM限制
        if len(self.request_times) >= self.rpm_limit:
            # 计算需要等待的时间
            oldest_request = min(self.request_times)
            wait_time = 60 - (current_time - oldest_request).total_seconds()
            if wait_time > 0:
                print(f"\n达到RPM限制，等待 {wait_time:.1f} 秒...")
                time.sleep(wait_time)

        # 检查最小间隔时间
        if self.request_times:
            time_since_last = (current_time - self.request_times[-1]).total_seconds()
            if time_since_last < self.min_interval:
                wait_time = self.min_interval - time_since_last
                print(f"\n确保最小间隔，等待 {wait_time:.1f} 秒...")
                time.sleep(wait_time)

        # 记录当前请求时间
        self.request_times.append(datetime.now())


# 定义Pydantic模型

class ProcessingMeta(BaseModel):
    """处理元数据"""
    api_url: str = Field(description="API URL")
    model: str = Field(description="使用的模型")
    rpm_limit: int = Field(description="RPM限制")
    min_interval: float = Field(description="最小请求间隔（秒）")
    processing_time: float = Field(description="处理耗时（秒）")
    timestamp: str = Field(description="处理时间戳")
    image_path: str = Field(description="图片路径")
    filename: str = Field(description="文件名")

class HymnData(BaseModel):
    """赞美诗数据结构"""
    index: str = Field(description="文件名中的数字，程序生成")
    hymn_number: str = Field(description="赞美诗编号（通常在左上角或右上角）")
    title: str = Field(description="主标题")
    subtitle: str = Field(description="副标题")
    meter_name: str = Field(description="韵律名称，副标题下面的一行，例如C.M., S.M., 8.6.8.6等")
    theme: str = Field(description="主题，通常左上或右上角。有层级的话（根据字体粗细）请用'>'分隔，例如'Devotional > Forward with Jesus'")
    lyrics_author: str = Field(description="作词作者信息，包括所有原始文字样式（如前缀、括号信息等），保留换行符。例如'Da-ling Ren 1981\ntr. J. J. Dai 1992\nalt. Ivy Balchin and W. H. Wong 1996'")
    music_author: str = Field(description="作曲作者信息，包括所有原始文字样式（如前缀、括号信息等），保留换行符")
    lyrics: str = Field(description="""按照歌唱的顺序提取歌词：

- 副歌部分如果重复，也重复输出
- 每个verse序号用1.开头，独立一行
- 删除单词里多余的横线，调整为正常阅读的状态。例如heav-en-ly合并成heavenly，以及为了换行而切断的单词
- 每行不要太长，一般一句一行（到标点）
- 结尾的Amen只出现在最后一遍，前面空一行

最终输出格式示例，请严格模仿：
```
1.
Hark! the herald angels sing,
"Glory to the newborn King:
peace on earth, and mercy mild,
God and sinners reconciled!"
Joyful, all ye nations, rise,
join the triumph of the skies;
with th'angelic hosts proclaim,
"Christ is born in Bethlehem!"

[Refrain]
Hark! the herald angels sing,
"Glory to the newborn King"

2.
Christ, by highest heaven adored,
Christ, the everlasting Lord,
late in time behold him come,
offspring of the Virgin's womb:
veiled in flesh the Godhead see;
hail th'incarnate Deity,
pleased with us in flesh to dwell,
Jesus, our Immanuel.

[Refrain]
Hark! the herald angels sing,
"Glory to the newborn King"

3.
Hail the heaven-born Prince of Peace!
Hail the Sun of Righteousness!
Light and life to all he brings,
risen with healing in his wings.
Mild he lays his glory by,
born that we no more may die,
born to raise us from the earth,
born to give us second birth.

[Refrain]
Hark! the herald angels sing,
"Glory to the newborn King"

(Amen)
```""")
    meta: ProcessingMeta = Field(description="处理元数据")

def encode_image(image_path):
    """将图片文件编码为base64字符串"""
    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")
    except FileNotFoundError:
        print(f"错误: 找不到图片文件 {image_path}")
        return None
    except Exception as e:
        print(f"编码图片时出错: {e}")
        return None

def extract_number_from_filename(filename):
    """从文件名中提取数字"""
    # 匹配文件名中的数字部分
    match = re.search(r'(\d+)', filename)
    if match:
        return match.group(1)
    return "0"

def load_config():
    """从环境变量加载配置"""
    load_dotenv()

    config = {
        'base_url': os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1'),
        'api_key': os.getenv('OPENAI_API_KEY'),
        'model': os.getenv('OPENAI_MODEL', 'gpt-4o'),
        'image_path': './final/001.png',
        'rpm_limit': int(os.getenv('OPENAI_RPM_LIMIT', '10')),
        'max_retries': int(os.getenv('OPENAI_MAX_RETRIES', '3'))
    }

    # 初始化限流管理器
    rate_limiter = RateLimiter(config['rpm_limit'])

    print(f"限流配置: {config['rpm_limit']} RPM (最小间隔 {rate_limiter.min_interval:.1f} 秒)")

    # 验证必需的配置
    if not config['api_key']:
        print("错误: 未设置OPENAI_API_KEY环境变量")
        print("请在.env文件中设置你的OpenAI API密钥")
        sys.exit(1)

    return config, rate_limiter

def extract_hymn_data_from_image(image_path, config, rate_limiter):
    """从图片中提取赞美诗结构化数据"""
    import time

    # 记录开始时间
    start_time = time.time()

    # 编码图片
    base64_image = encode_image(image_path)
    if not base64_image:
        return None

    # 提取文件名中的数字作为index
    filename = os.path.basename(image_path)
    index = extract_number_from_filename(filename)

    # 创建OpenAI客户端
    client = OpenAI(
        base_url=config['base_url'],
        api_key=config['api_key']
    )

    # 获取JSON Schema
    schema = HymnData.model_json_schema()

    # 构建提示词
    prompt = f"""请从这张赞美诗图片中提取结构化数据。

严格按照以下JSON Schema格式输出，不要添加任何解释文字：

```json
{json.dumps(schema, ensure_ascii=False, indent=2)}
```

特别要求：
1. index字段值设置为：{index}
2. meta字段将在后处理中自动填充，无需提取
3. meter_name字段：韵律名称，通常是副标题下面的一行，例如C.M., S.M., 8.6.8.6, L.M.等韵律标记
4. lyrics_author字段：作词作者信息，提取完整的原始文字样式，包括"Words by"、"词"等前缀和括号信息，保留换行符
5. music_author字段：作曲作者信息，提取完整的原始文字样式，包括"Music by"、"曲"等前缀和括号信息，保留换行符
6. 歌词格式要求：
   - 按照歌唱顺序提取歌词
   - 副歌部分如果重复，也重复输出
   - 识别歌谱中多余的横线，例如heav-en-ly合并成heavenly，以及为了换行而切断的单词
   - 每行不要太长，一般一句一行（到标点）
   - 结尾的Amen只出现在最后一遍
7. 只输出JSON，不要其他任何内容
8. 如果某个字段无法识别，用空字符串表示"""

    # 重试逻辑 - 覆盖整个处理流程
    for retry_count in range(config['max_retries']):
        try:
            # 限流等待
            rate_limiter.wait_if_needed()

            # 调用OpenAI API
            response = client.chat.completions.create(
                model=config['model'],
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=4000,
                temperature=0.1
            )

            # 提取结果
            result_text = response.choices[0].message.content.strip()

            # 清理可能的markdown标记
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            result_text = result_text.strip()

            print("AI识别完成！")

            # 解析JSON
            hymn_data = json.loads(result_text)

            # 计算处理时间
            processing_time = time.time() - start_time

            # 创建元数据
            meta = ProcessingMeta(
                api_url=config['base_url'],
                model=config['model'],
                rpm_limit=config['rpm_limit'],
                min_interval=rate_limiter.min_interval,
                processing_time=processing_time,
                timestamp=datetime.now().isoformat(),
                image_path=image_path,
                filename=filename
            )

            # 添加元数据到数据中
            hymn_data['meta'] = meta.model_dump()

            # 使用Pydantic验证数据
            validated_data = HymnData(**hymn_data)
            print("数据验证成功！")
            return validated_data.model_dump()

        except json.JSONDecodeError as e:
            print(f"\nJSON解析错误 (尝试 {retry_count + 1}/{config['max_retries']}): {e}")
            print(f"原始内容长度: {len(result_text) if 'result_text' in locals() else 'N/A'}")
            if retry_count < config['max_retries'] - 1:
                print("JSON解析失败，立即重试...")
                continue
            else:
                print(f"已达到最大重试次数 {config['max_retries']}，放弃处理")
                return None

        except Exception as e:
            # 捕获所有异常，包括网络错误、数据验证错误等
            error_type = type(e).__name__
            print(f"\n处理失败 (尝试 {retry_count + 1}/{config['max_retries']}) [{error_type}]: {e}")

            if retry_count < config['max_retries'] - 1:
                print("立即重试...")
                continue
            else:
                print(f"已达到最大重试次数 {config['max_retries']}，放弃处理")
                return None

def save_hymn_data_to_file(hymn_data, image_path, output_dir):
    """将赞美诗数据保存到JSON文件"""
    # 生成输出文件名
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    output_file = os.path.join(output_dir, f"{base_name}_structured.json")

    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(hymn_data, f, ensure_ascii=False, indent=2)
        return output_file
    except Exception as e:
        print(f"保存数据时出错: {e}")
        return None

def get_pending_files(input_dir, output_dir):
    """
    获取待处理的文件列表
    对比输入目录和输出目录，返回尚未处理的文件
    """
    # 确保目录存在
    if not os.path.exists(input_dir):
        print(f"错误: 输入目录不存在: {input_dir}")
        sys.exit(1)

    if not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        print(f"创建输出目录: {output_dir}")

    # 获取输入目录中的所有图片文件
    input_files = [f for f in os.listdir(input_dir)
                   if f.lower().endswith(FILE_EXTENSIONS)]
    input_files.sort()  # 自然排序

    # 获取已处理的文件
    processed_files = set()
    if os.path.exists(output_dir):
        for f in os.listdir(output_dir):
            if f.endswith('_structured.json'):
                # 提取对应的图片文件名
                base_name = f.replace('_structured.json', '')
                # 查找对应的图片文件（支持不同扩展名）
                for ext in FILE_EXTENSIONS:
                    potential_file = base_name + ext
                    if potential_file in input_files:
                        processed_files.add(potential_file)
                        break

    # 计算待处理的文件
    pending_files = [f for f in input_files if f not in processed_files]

    print(f"输入目录: {input_dir}")
    print(f"输出目录: {output_dir}")
    print(f"总文件数: {len(input_files)}")
    print(f"已处理: {len(processed_files)}")
    print(f"待处理: {len(pending_files)}")

    return pending_files

def format_time(seconds):
    """格式化时间显示"""
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}m{secs}s"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        return f"{hours}h{minutes}m"

def batch_extract_hymns(input_dir, output_dir):
    """批量提取赞美诗数据"""
    import time

    pending_files = get_pending_files(input_dir, output_dir)

    if not pending_files:
        print("所有文件都已处理完成！")
        return

    # 加载配置
    config, rate_limiter = load_config()

    print(f"使用模型: {config['model']}")
    print(f"开始批量处理 {len(pending_files)} 个文件...")
    print("=" * 80)

    # 时间统计
    start_time = time.time()
    processing_times = []

    for i, filename in enumerate(pending_files, 1):
        file_start_time = time.time()
        image_path = os.path.join(input_dir, filename)

        # 显示当前处理的进度条（处理前）
        total_elapsed = time.time() - start_time
        progress_percent = ((i - 1) / len(pending_files)) * 100
        bar_length = 30
        filled_length = int(bar_length * (i - 1) // len(pending_files))
        bar = '█' * filled_length + '░' * (bar_length - filled_length)

        # 计算预计时间（如果有历史数据）
        if processing_times:
            avg_time = sum(processing_times) / len(processing_times)
            eta = avg_time * (len(pending_files) - i + 1)
            current_speed = (i - 1) / total_elapsed * 3600 if total_elapsed > 0 else 0
            progress_line = (f"[{i}/{len(pending_files)}] "
                           f"{bar} "
                           f"{progress_percent:5.1f}% | "
                           f"{filename} | "
                           f"总:{format_time(total_elapsed)} | "
                           f"剩余:{format_time(eta)} | "
                           f"平均:{avg_time:.1f}s/f | "
                           f"速度:{current_speed:.1f}/h")
        else:
            progress_line = (f"[{i}/{len(pending_files)}] "
                           f"{bar} "
                           f"{progress_percent:5.1f}% | "
                           f"{filename} | "
                           f"总:{format_time(total_elapsed)}")

        print(f"\r{progress_line}", end='', flush=True)

        try:
            # 提取数据
            hymn_data = extract_hymn_data_from_image(image_path, config, rate_limiter)

            file_processing_time = time.time() - file_start_time
            processing_times.append(file_processing_time)

            # 重新计算统计信息并更新显示
            total_elapsed = time.time() - start_time
            avg_time = sum(processing_times) / len(processing_times)
            remaining_files = len(pending_files) - i
            eta = avg_time * remaining_files
            progress_percent = (i / len(pending_files)) * 100

            filled_length = int(bar_length * i // len(pending_files))
            bar = '█' * filled_length + '░' * (bar_length - filled_length)

            # 计算当前处理速度
            current_speed = i / total_elapsed * 3600 if total_elapsed > 0 else 0

            # 更新进度显示（处理后）
            progress_line = (f"[{i}/{len(pending_files)}] "
                           f"{bar} "
                           f"{progress_percent:5.1f}% | "
                           f"{filename} | "
                           f"文件:{format_time(file_processing_time)} | "
                           f"总:{format_time(total_elapsed)} | "
                           f"剩余:{format_time(eta)} | "
                           f"平均:{avg_time:.1f}s/f | "
                           f"速度:{current_speed:.1f}/h")

            print(f"\r{progress_line}", end='', flush=True)

            if hymn_data:
                # 保存数据
                output_file = save_hymn_data_to_file(hymn_data, image_path, output_dir)
                if output_file:
                    continue  # 成功处理，继续下一个
                else:
                    print(f"\n[ERROR] 保存失败: {filename}")
                    sys.exit(1)
            else:
                print(f"\n[ERROR] 数据提取失败: {filename}")
                sys.exit(1)

        except Exception as e:
            print(f"\n[ERROR] 处理 {filename} 时发生错误: {e}")
            print("程序终止，请检查错误后重新运行")
            sys.exit(1)

    # 最后换行，避免与最终统计混在一起
    print()

    # 最终统计
    total_time = time.time() - start_time
    print("\n" + "=" * 80)
    print("批量处理完成！")
    print("处理统计:")
    print(f"   - 总文件数: {len(pending_files)}")
    print(f"   - 总耗时: {format_time(total_time)}")
    print(f"   - 平均耗时: {total_time / len(pending_files):.1f}s/文件")
    print(f"   - 最快文件: {format_time(min(processing_times))}")
    print(f"   - 最慢文件: {format_time(max(processing_times))}")
    print(f"   - 处理速度: {len(pending_files) / total_time * 3600:.1f} 文件/小时")

def main():
    """主函数"""
    print("=== 赞美诗结构化数据提取脚本 ===")

    # 默认使用配置文件中的目录
    input_dir = DIRECTORIES['merge']
    output_dir = DIRECTORIES['extract']

    batch_extract_hymns(input_dir, output_dir)

if __name__ == "__main__":
    # 检查命令行参数
    if len(sys.argv) > 1:
        arg = sys.argv[1]

        if arg == '--help' or arg == '-h':
            print("用法: python3 step3_extract_hymn_structured.py [选项]")
            print("选项:")
            print("  无参数             批量处理merge目录中的所有图片")
            print("  <图片路径>         处理单个图片文件")
            print("  --help, -h         显示帮助信息")
            print()
            print("配置目录:")
            print(f"  输入目录: {DIRECTORIES['merge']}")
            print(f"  输出目录: {DIRECTORIES['extract']}")
            sys.exit(0)

        # 如果提供了图片路径参数，处理单个文件
        image_path = arg

        # 创建临时配置
        load_dotenv()
        config = {
            'base_url': os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1'),
            'api_key': os.getenv('OPENAI_API_KEY'),
            'model': os.getenv('OPENAI_MODEL', 'gpt-4o'),
            'image_path': image_path,
            'rpm_limit': int(os.getenv('OPENAI_RPM_LIMIT', '10')),
            'max_retries': int(os.getenv('OPENAI_MAX_RETRIES', '3'))
        }

        # 初始化限流管理器
        rate_limiter = RateLimiter(config['rpm_limit'])
        print(f"限流配置: {config['rpm_limit']} RPM (最小间隔 {rate_limiter.min_interval:.1f} 秒)")

        if not config['api_key']:
            print("错误: 未设置OPENAI_API_KEY环境变量")
            sys.exit(1)

        if not os.path.exists(image_path):
            print(f"错误: 图片文件不存在: {image_path}")
            sys.exit(1)

        print(f"使用命令行指定的图片: {image_path}")
        hymn_data = extract_hymn_data_from_image(image_path, config, rate_limiter)

        if hymn_data:
            print("\n=== 识别结果 ===")
            print(json.dumps(hymn_data, ensure_ascii=False, indent=2))
            print("=" * 50)
            # 保存到extract目录
            os.makedirs(DIRECTORIES['extract'], exist_ok=True)
            save_hymn_data_to_file(hymn_data, image_path, DIRECTORIES['extract'])
        else:
            print("数据提取失败")
    else:
        # 使用默认配置文件进行批量处理
        main()