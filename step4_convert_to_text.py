#!/usr/bin/env python3
"""
赞美诗处理流程 - Step 4: 文本格式转换

本脚本是赞美诗处理流程的第四步，主要功能包括：
1. 读取Step 3生成的结构化JSON数据
2. 将JSON数据转换为格式化的文本文件
3. 生成规范化的文件名格式：{index}_HYMN_{标题}.txt
4. 格式化文本内容，包含标题、副标题、韵律、主题、词曲作者和歌词
5. 支持批量处理和断点续传功能
6. 提供详细的处理进度和统计信息

输出文本格式：
# {index} {标题}
副标题：{副标题}
韵律：{韵律名称}
主题：{主题分类}
词作者：{词作者信息}
曲作者：{曲作者信息}

歌词：
{格式化的歌词内容}

文件名规则：
- 使用index作为前缀
- 标题转换为英文大写，特殊字符替换为下划线
- 格式：{index}_HYMN_{清理后的标题}.txt
- 标题长度限制为50字符

使用方法：
- python3 step4_convert_to_text.py                      # 批量转换extract目录中的所有JSON文件
- python3 step4_convert_to_text.py 001_structured.json  # 转换单个JSON文件
- python3 step4_convert_to_text.py --help               # 显示帮助信息

处理流程：
1. 扫描extract目录中的_structured.json文件
2. 对比text目录，识别待转换的文件
3. 加载JSON数据并验证格式
4. 格式化文本内容
5. 生成规范化的文本文件
"""

import os
import sys
import json
import re
import time
from config import DIRECTORIES

def format_filename(index, title):
    """
    格式化文件名：{index}_HYMN_{title}.txt
    清理特殊字符，确保文件名合法
    """
    # 使用index作为文件名前缀
    number = index

    # 清理标题：将所有非字母数字转换为下划线，并合并连续的下划线
    clean_title = title.strip()
    # 替换所有非字母数字字符为下划线
    clean_title = re.sub(r'[^a-zA-Z0-9]', '_', clean_title)
    # 合并连续的下划线
    clean_title = re.sub(r'_+', '_', clean_title)
    # 移除开头和结尾的下划线
    clean_title = clean_title.strip('_')
    # 转换为大写
    clean_title = clean_title.upper()
    # 限制长度
    if len(clean_title) > 50:
        clean_title = clean_title[:50]

    return f"{number}_HYMN_{clean_title}.txt"

def format_hymn_text(hymn_data):
    """
    格式化赞美诗文本内容
    """
    # 提取数据
    index = hymn_data.get('index', '')
    title = hymn_data.get('title', '')
    subtitle = hymn_data.get('subtitle', '')
    meter_name = hymn_data.get('meter_name', '')
    theme = hymn_data.get('theme', '')
    lyrics = hymn_data.get('lyrics', '')
    lyrics_author = hymn_data.get('lyrics_author', '')
    music_author = hymn_data.get('music_author', '')

    # 构建标题行
    title_line = f"#{index} {title}".strip()

    # 构建内容
    content_parts = [title_line]

    # 添加副标题（如果存在）
    if subtitle and subtitle.strip():
        content_parts.append(f"副标题：{subtitle.strip()}")

    # 添加韵律名称（如果存在）
    if meter_name and meter_name.strip():
        content_parts.append(f"韵律：{meter_name.strip()}")

    # 添加主题（如果存在）
    if theme and theme.strip():
        # 将换行符替换为 -
        clean_theme = theme.strip().replace('\n', ' - ')
        content_parts.append(f"主题：{clean_theme}")

    # 添加词作者信息
    lyrics_author = hymn_data.get('lyrics_author', '').strip()
    if lyrics_author:
        content_parts.append(f"词作者：{lyrics_author}")

    # 添加曲作者信息
    music_author = hymn_data.get('music_author', '').strip()
    if music_author:
        content_parts.append(f"曲作者：{music_author}")

    # 添加空行分隔
    content_parts.append("")
    content_parts.append("歌词：")

    # 添加歌词
    if lyrics and lyrics.strip():
        content_parts.append(lyrics.strip())

    return '\n'.join(content_parts)

def load_json_file(file_path):
    """
    加载JSON文件
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"错误: 找不到文件 {file_path}")
        return None
    except json.JSONDecodeError as e:
        print(f"错误: JSON解析失败 {file_path}: {e}")
        return None
    except Exception as e:
        print(f"错误: 读取文件失败 {file_path}: {e}")
        return None

def save_text_file(content, file_path):
    """
    保存文本文件
    """
    try:
        # 确保目录存在
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"错误: 保存文件失败 {file_path}: {e}")
        return False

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

    # 获取输入目录中的所有JSON文件
    input_files = [f for f in os.listdir(input_dir) if f.endswith('_structured.json')]
    input_files.sort()  # 自然排序

    # 获取已处理的文件
    processed_files = set()
    if os.path.exists(output_dir):
        for f in os.listdir(output_dir):
            if f.endswith('.txt'):
                processed_files.add(f)

    # 计算待处理的文件
    pending_files = []
    for json_file in input_files:
        try:
            # 尝试加载JSON以确定输出文件名
            json_path = os.path.join(input_dir, json_file)
            hymn_data = load_json_file(json_path)
            if hymn_data:
                # 生成预期的输出文件名
                index = hymn_data.get('index', '')
                title = hymn_data.get('title', '')
                expected_txt = format_filename(index, title)

                if expected_txt not in processed_files:
                    pending_files.append(json_file)
        except Exception as e:
            print(f"警告: 处理文件 {json_file} 时出错: {e}")
            continue

    print(f"输入目录: {input_dir}")
    print(f"输出目录: {output_dir}")
    print(f"总JSON文件数: {len(input_files)}")
    print(f"已转换: {len(processed_files)}")
    print(f"待转换: {len(pending_files)}")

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

def batch_convert_to_text(input_dir, output_dir):
    """批量转换JSON为文本格式"""
    pending_files = get_pending_files(input_dir, output_dir)

    if not pending_files:
        print("所有文件都已转换完成！")
        return

    print(f"开始批量转换 {len(pending_files)} 个文件...")
    print("=" * 80)

    # 时间统计
    start_time = time.time()
    processing_times = []

    for i, json_file in enumerate(pending_files, 1):
        file_start_time = time.time()
        json_path = os.path.join(input_dir, json_file)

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
                           f"{json_file} | "
                           f"总:{format_time(total_elapsed)} | "
                           f"剩余:{format_time(eta)} | "
                           f"平均:{avg_time:.1f}s/f | "
                           f"速度:{current_speed:.1f}/h")
        else:
            progress_line = (f"[{i}/{len(pending_files)}] "
                           f"{bar} "
                           f"{progress_percent:5.1f}% | "
                           f"{json_file} | "
                           f"总:{format_time(total_elapsed)}")

        print(f"\r{progress_line}", end='', flush=True)

        try:
            # 加载JSON数据
            hymn_data = load_json_file(json_path)
            if not hymn_data:
                print(f"\n[ERROR] 加载失败: {json_file}")
                sys.exit(1)

            # 格式化文本内容
            text_content = format_hymn_text(hymn_data)

            # 生成输出文件名
            index = hymn_data.get('index', '')
            title = hymn_data.get('title', '')
            output_filename = format_filename(index, title)
            output_path = os.path.join(output_dir, output_filename)

            # 保存文本文件
            if not save_text_file(text_content, output_path):
                print(f"\n[ERROR] 保存失败: {output_filename}")
                sys.exit(1)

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
                           f"{json_file} -> {output_filename} | "
                           f"文件:{format_time(file_processing_time)} | "
                           f"总:{format_time(total_elapsed)} | "
                           f"剩余:{format_time(eta)} | "
                           f"平均:{avg_time:.1f}s/f | "
                           f"速度:{current_speed:.1f}/h")

            print(f"\r{progress_line}", end='', flush=True)

        except Exception as e:
            print(f"\n[ERROR] 处理 {json_file} 时发生错误: {e}")
            print("程序终止，请检查错误后重新运行")
            sys.exit(1)

    # 最后换行，避免与最终统计混在一起
    print()

    # 最终统计
    total_time = time.time() - start_time
    print("\n" + "=" * 80)
    print("批量转换完成！")
    print("处理统计:")
    print(f"   - 总文件数: {len(pending_files)}")
    print(f"   - 总耗时: {format_time(total_time)}")
    print(f"   - 平均耗时: {total_time / len(pending_files):.1f}s/文件")
    print(f"   - 最快文件: {format_time(min(processing_times))}")
    print(f"   - 最慢文件: {format_time(max(processing_times))}")
    print(f"   - 处理速度: {len(pending_files) / total_time * 3600:.1f} 文件/小时")

def convert_single_file(json_path, output_dir):
    """转换单个文件"""
    if not os.path.exists(json_path):
        print(f"错误: 文件不存在: {json_path}")
        return False

    print(f"处理单个文件: {json_path}")

    # 加载JSON数据
    hymn_data = load_json_file(json_path)
    if not hymn_data:
        print("数据加载失败")
        return False

    # 格式化文本内容
    text_content = format_hymn_text(hymn_data)

    # 生成输出文件名
    index = hymn_data.get('index', '')
    title = hymn_data.get('title', '')
    output_filename = format_filename(index, title)
    output_path = os.path.join(output_dir, output_filename)

    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    # 保存文本文件
    if save_text_file(text_content, output_path):
        print(f"转换成功: {output_path}")
        print("\n=== 转换结果预览 ===")
        print(text_content[:500] + ("..." if len(text_content) > 500 else ""))
        print("=" * 50)
        return True
    else:
        print("转换失败")
        return False

def main():
    """主函数"""
    print("=== 赞美诗文本格式转换脚本 ===")

    # 默认使用配置文件中的目录
    input_dir = DIRECTORIES['extract']
    output_dir = DIRECTORIES['text']

    batch_convert_to_text(input_dir, output_dir)

if __name__ == "__main__":
    # 检查命令行参数
    if len(sys.argv) > 1:
        arg = sys.argv[1]

        if arg == '--help' or arg == '-h':
            print("用法: python3 step4_convert_to_text.py [选项]")
            print("选项:")
            print("  无参数             批量转换extract目录中的所有JSON文件")
            print("  <JSON路径>         转换单个JSON文件")
            print("  --help, -h         显示帮助信息")
            print()
            print("配置目录:")
            print(f"  输入目录: {DIRECTORIES['extract']}")
            print(f"  输出目录: {DIRECTORIES['text']}")
            sys.exit(0)

        # 如果提供了JSON文件路径参数，转换单个文件
        json_path = arg

        if not os.path.exists(json_path):
            print(f"错误: JSON文件不存在: {json_path}")
            sys.exit(1)

        # 保存到text目录
        output_dir = DIRECTORIES['text']
        convert_single_file(json_path, output_dir)
    else:
        # 使用默认配置文件进行批量处理
        main()