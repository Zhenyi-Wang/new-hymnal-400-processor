# New Hymnal 400 Processor

New Hymnal 400 (Eng Ver) 扫描件处理工具，将书本扫描件自动处理成结构化数据，支持批量处理。

## 关于 New Hymnal 400

New Hymnal 400 (Eng Ver) 是一本包含 400 首英文赞美诗的赞美诗集。

## 工作原理

书本扫描件通常包含两种页面：
- **有标题页面**：每首赞美诗的开始，有编号和标题
- **无标题页面**：延续内容，没有新标题

工具会自动识别这两种页面，将无标题页面合并到前面的有标题页面，最终生成完整的赞美诗数据。

## 快速开始

```bash
# 1. 安装依赖
pip install openai pydantic python-dotenv flask

# 2. 配置 API
echo "OPENAI_API_KEY=你的API密钥" > .env

# 3. 放入原始扫描件到 orig/ 目录

# 4. 运行完整流程
python3 step1_add_grid.py          # 添加网格线和检测
python3 step2_merge_sheets.py      # 合并页面
python3 step3_extract_hymn_structured.py  # 提取结构化数据
python3 step4_convert_to_text.py   # 转换为文本格式
python3 step5_proofreader.py       # 启动Web校对工具
```

## 详细使用流程

### 第一步：准备文件
1. 创建 `orig` 文件夹
2. 将所有扫描件图片（PNG/JPG）放入 `orig` 文件夹
3. 程序会自动排序，支持多种命名格式（如：001.jpg, Img52-52.png, page1_2.jpg等）

### 第二步：调试切割参数
1. 打开 `config.py` 文件，调整参数：
   ```python
   DETECTION_REGION = (1300, 1800, 300, 500)  # 标题所在区域
   IMAGE_PROCESS_CONFIG = {
       'cut_line_position': 600,           # 切割位置
       'cut_bottom_from_previous': 200,    # 底部剪切
   }
   ```

2. 运行调试：
   ```bash
   python3 step1_add_grid.py
   ```

3. 查看 `grid` 文件夹中的结果：
   - **红色框**：检测标题的区域
   - **蓝色横线**：切割位置

4. 如果位置不对，修改 `config.py` 后重新运行

### 第三步：自动合并页面
```bash
python3 step2_merge_sheets.py
```
结果保存在 `merge` 文件夹中。

### 第四步：提取结构化数据
```bash
python3 step3_extract_hymn_structured.py
```
- 使用 OpenAI Vision API 识别赞美诗信息
- 保存为 JSON 文件到 `extract` 文件夹
- 支持断点续传

### 第五步：转换为文本格式
```bash
python3 step4_convert_to_text.py
```
生成格式化的文本文件到 `text` 文件夹。

### 第六步：Web 校对工具
```bash
python3 step5_proofreader.py
```
- 访问 http://localhost:8080
- 左侧显示歌谱图片，右侧显示 JSON 表单
- 支持在线编辑和保存

## 目录结构

```
project/
├── orig/          # [输入] 原始扫描件
├── grid/          # [输出] 调试可视化图片
├── merge/         # [输出] 合并后的完整赞美诗图片
├── extract/       # [输出] 结构化 JSON 数据
├── text/          # [输出] 格式化文本文件
├── config.py      # [配置] 切割参数配置
└── .env          # [配置] API 密钥配置
```

## 输出结果示例

**JSON 文件** (`extract/001_structured.json`)：
```json
{
  "index": 1,
  "hymn_number": "1",
  "title": "Holy, Holy, Holy",
  "subtitle": null,
  "meter_name": "C.M.",
  "theme": ["God", "Trinity"],
  "lyrics_author": {"name": "Reginald Heber", "year": "1826"},
  "music_author": {"name": "John Bacchus Dykes", "year": "1861"},
  "lyrics": "1. Holy, holy, holy! Lord God Almighty!\nEarly in the morning our song shall rise to thee...",
  "key": null,
  "time_signature": null
}
```

## 常用命令

### 调试模式
```bash
# 仅添加网格线，不检测文字
python3 step1_add_grid.py --no-detection

# 预览合并计划，不实际处理
python3 step2_merge_sheets.py --preview

# 自定义检测阈值
python3 step1_add_grid.py --threshold 15
```

### 单文件处理
```bash
# 处理单个图片
python3 step3_extract_hymn_structured.py merge/001.png

# 转换单个 JSON
python3 step4_convert_to_text.py extract/001_structured.json
```

### Web 校对工具
```bash
# 指定端口
python3 step5_proofreader.py --port 9000

# 允许外部访问
python3 step5_proofreader.py --host 0.0.0.0

# 调试模式
python3 step5_proofreader.py --debug
```

## 依赖项

```
openai           # OpenAI API 客户端
pydantic         # 数据验证
python-dotenv    # 环境变量管理
flask            # Web 校对工具
Pillow           # 图像处理
```

## 常见问题

**Q: 如何知道检测区域设置对不对？**
A: 运行 step1 后，查看 `grid` 文件夹，红色框应该准确框住标题区域。

**Q: 切割位置怎么调？**
A: 调整 `config.py` 中的 `cut_line_position` 和 `cut_bottom_from_previous` 数值。

**Q: 处理到一半断了怎么办？**
A: 直接重新运行，程序会自动从上次中断的地方继续。

**Q: 支持哪些图片格式？**
A: PNG、JPG、JPEG、BMP、GIF、TIFF，建议 300 DPI 扫描质量。

**Q: API 调用限流怎么办？**
A: 调整 `.env` 中的 `OPENAI_RPM_LIMIT` 参数。
