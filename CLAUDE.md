# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

New Hymnal 400 Processor - New Hymnal 400 (Eng Ver) 扫描件处理工具
- 输入：赞美诗书本扫描件
- 输出：结构化 JSON 数据 + 格式化文本
- 技术栈：Python + OpenAI Vision + Flask

## 常用命令

### 完整处理流程
```bash
# 步骤1：添加网格线和文字检测（调试切割参数）
python3 step1_add_grid.py

# 步骤2：自动合并页面
python3 step2_merge_sheets.py

# 步骤3：提取结构化数据（需要配置OpenAI API）
python3 step3_extract_hymn_structured.py

# 步骤4：转换为文本格式
python3 step4_convert_to_text.py

# 步骤5：Web校对工具（可视化校对和修正）
python3 step5_proofreader.py
```

### 调试和预览模式
```bash
# 仅添加网格线，不检测文字
python3 step1_add_grid.py --no-detection

# 预览合并计划，不实际处理
python3 step2_merge_sheets.py --preview

# 设置自定义检测阈值
python3 step1_add_grid.py --threshold 15
```

### 单文件处理
```bash
# 处理单个图片提取结构化数据
python3 step3_extract_hymn_structured.py merge/001.png

# 转换单个JSON文件为文本
python3 step4_convert_to_text.py extract/001_structured.json
```

### Step5 Web校对工具
```bash
# 启动Web校对工具（默认端口8080）
python3 step5_proofreader.py

# 指定端口启动
python3 step5_proofreader.py --port 9000

# 允许外部访问
python3 step5_proofreader.py --host 0.0.0.0

# 启动调试模式
python3 step5_proofreader.py --debug

# 跳过依赖检查
python3 step5_proofreader.py --skip-deps
```

### 依赖安装
```bash
# Step3 需要 OpenAI SDK 和 Pydantic
pip install openai pydantic python-dotenv

# Step5 需要 Flask
pip install flask

# 或安装全部依赖
pip install -r requirements.txt  # 如果存在
```

## 高层架构

### 数据流水线
```
orig (原始扫描件) → grid (调试可视化) → merge (合并页面) → extract (结构化JSON) → text (格式化文本)
                                                                      ↓
                                                              Web校对界面 (step5)
```

### 核心处理逻辑

**步骤1**：图像预处理和检测
- 在原始图片上添加网格线（50px细线 + 100px粗线）
- 标识文字检测区域（红色框标识）
- 检测指定区域内黑色像素比例判断是否有文字
- 动态生成带检测状态的文件名

**步骤2**：智能页面合并
- 识别有标题页面vs无标题延续页面
- 对无标题页面按切割线分割，保留下半部分
- 垂直拼接多个部分生成完整赞美诗图片
- 支持底部剪切为拼接腾出空间

**步骤3**：AI结构化提取
- 使用OpenAI Vision API识别赞美诗各组成部分
- Pydantic模型验证和格式化数据
- 内置API限流管理器（默认10 RPM）
- 支持断点续传和批量处理

**步骤4**：文本格式化输出
- 将JSON转换为规范化文本格式
- 生成标准文件名：{index}_HYMN_{标题}.txt
- 包含完整的元数据信息（韵律、主题、词曲作者等）

**步骤5**：Web校对界面
- Flask 后端服务器，内嵌 HTML 模板 (`step5_template.html`)
- 左侧显示 merge 目录的歌谱图片，右侧显示 extract 目录的 JSON 表单
- API 端点：`/api/hymn/<index>` (读取/保存)、`/api/list` (文件列表)、`/api/image/<index>` (图片)
- 实时保存修改到 JSON 文件，支持键盘快捷键操作 (Ctrl+S 保存, ← → 切换)

### 数据模型 (Step3 - Pydantic)

Step3 使用 Pydantic 进行数据验证和格式化：

```python
class HymnData(BaseModel):
    index: int              # 文件名数字索引
    hymn_number: str        # 赞美诗编号
    title: str              # 主标题
    subtitle: str | None    # 副标题
    meter_name: str         # 韵律名称 (C.M., L.M., 8.6.8.6等)
    theme: list[str]        # 主题分类 (支持层级)
    lyrics_author: AuthorInfo | None  # 作词信息
    music_author: AuthorInfo | None  # 作曲信息
    lyrics: str             # 歌词 (按歌唱顺序，含副歌重复)
    key: str | None         # 调号
    time_signature: str | None  # 拍号
    meta: ProcessingMeta    # 处理元数据
```

### API 限流 (Step3 - RateLimiter)

内置 `RateLimiter` 类管理 OpenAI API 调用：
- `rpm_limit`: 每分钟最大请求数 (默认 10)
- `min_interval`: 最小请求间隔 (60 / rpm_limit)
- 自动等待以符合限制，避免 429 错误

### 配置管理
所有参数集中在`config.py`：
- `DETECTION_REGION`: 文字检测区域坐标
- `IMAGE_PROCESS_CONFIG`: 切割线和拼接参数
- `TEXT_DETECTION`: 黑色像素阈值设置
- `DIRECTORIES`: 各阶段目录路径

### 重要开发指导

**参数调优优先级**：
1. 首先调整`DETECTION_REGION`确保红色框准确框住标题区域
2. 然后调整`cut_line_position`和`cut_bottom_from_previous`优化切割效果
3. 最后根据需要调整`black_threshold`和`default_threshold_percent`

**处理400首阿们颂的特殊情况**：
由于排版问题，阿们颂会被识别为2首，需要手动合并处理。

**API配置**：
- 支持`.env`文件配置API密钥
- 可自定义API端点、模型和限流参数
- 内置重试机制（默认3次）

**文件排序规则**：
使用自然排序算法，正确处理2位和3位数字的文件名（如Img52-52.png）

**断点续传机制**：
- Step3 和 Step4 都支持自动检测已处理文件
- 中断后可重新运行，自动跳过已完成部分
- 通过对比输入和输出目录实现

### JSON 数据格式规范

extract 目录下的 `_structured.json` 文件应遵循：
- `lyrics` 字段：无行尾空格 (` \n` → `\n`)
- 缩写转换：heav'n → heaven, ev'ry → every, thro' → through, o'er → over 等
- 段落编号：单节无段号，多节有段号 (1. 2. 3.)
- meter_name：小写规范 (six lines 而非 six Lines)
- 副歌标记：使用 `[Refrain]` 格式