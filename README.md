# 赞美诗扫描件处理工具

将英文赞美诗书本扫描件自动处理成结构化数据，支持批量处理。

## 工作原理

书本扫描件通常包含两种页面：
- **有标题页面**：每首赞美诗的开始，有编号和标题
- **无标题页面**：延续内容，没有新标题

工具会自动识别这两种页面，将无标题页面合并到前面的有标题页面，最终生成完整的赞美诗数据。
**注意：400首阿们颂由于排版问题，识别成2首，需要手动处理**

## 完整使用流程

### 第一步：准备文件
1. 创建 `orig` 文件夹
2. 将所有扫描件图片（PNG/JPG）放入 `orig` 文件夹
3. 程序会自动排序，支持多种命名格式（如：001.jpg, Img52-52.png, page1_2.jpg等）

### 第二步：调试切割参数
1. 打开 `config.py` 文件，找到这些参数：
   ```python
   # 检测区域：需要根据你的扫描件调整
   DETECTION_REGION = (1300, 1800, 300, 500)  # 标题所在区域

   # 切割位置：调整这些数值
   IMAGE_PROCESS_CONFIG = {
       'cut_line_position': 600,           # 无标题页面的切割位置
       'cut_bottom_from_previous': 200,    # 从标题页底部剪切多少
   }
   ```

2. 运行调试命令：
   ```bash
   python3 step1_add_grid.py
   ```

3. 查看 `grid` 文件夹中的结果图片：
   - **红色框**：检测标题的区域
   - **蓝色横线**：切割位置
     - 有标题页面：蓝色线在底部（表示从这里剪切）
     - 无标题页面：蓝色线在中间（表示从这里切割）

4. 如果切割位置不对，修改 `config.py` 中的参数，重新运行 step1，直到满意为止

### 第三步：自动合并页面
```bash
python3 step2_merge_sheets.py
```

程序会：
- 自动检测哪些页面有标题
- 给有标题的页面编号（1, 2, 3...）
- 将无标题页面合并到前面的有标题页面
- 结果保存在 `merge` 文件夹中

### 第四步：配置AI参数
1. 创建 `.env` 文件，内容如下：
   ```bash
   OPENAI_API_KEY=你的API密钥
   OPENAI_BASE_URL=https://api.openai.com/v1
   OPENAI_MODEL=gpt-4o
   OPENAI_RPM_LIMIT=10
   ```

2. 将 `你的API密钥` 替换为真实的 OpenAI API Key

### 第五步：提取结构化数据
```bash
python3 step3_extract_hymn_structured.py
```

程序会：
- 自动处理 `merge` 文件夹中的所有图片
- 使用AI识别赞美诗信息（标题、作者、歌词等）
- 保存为JSON文件到 `extract` 文件夹
- 支持断点续传，如果中断可以继续运行

## 目录结构说明
```
project/
├── orig/          # [放这里] 原始扫描件
├── grid/          # [自动生成] 调试可视化图片
├── merge/         # [自动生成] 合并后的完整赞美诗
├── extract/       # [自动生成] 最终JSON数据
├── config.py      # [需要修改] 切割参数配置
└── .env          # [需要创建] AI API配置
```

## 输出结果示例

最终会在 `extract` 文件夹生成这样的JSON文件：
```json
{
  "hymn_number": "1",
  "title": "Holy, Holy, Holy",
  "lyrics_author": {"name": "Reginald Heber", "year": "1826"},
  "music_author": {"name": "John Bacchus Dykes", "year": "1861"},
  "lyrics": "1. Holy, holy, holy! Lord God Almighty!\nEarly in the morning our song shall rise to thee..."
}
```

## 常见问题

**Q: 如何知道检测区域设置对不对？**
A: 运行 step1 后，查看 `grid` 文件夹，红色框应该准确框住标题区域。

**Q: 切割位置怎么调？**
A: 看蓝色横线位置是否合适，调整 `config.py` 中的 `cut_line_position` 和 `cut_bottom_from_previous` 数值。

**Q: 处理到一半断了怎么办？**
A: 直接重新运行 step3，程序会自动从上次中断的地方继续。

**Q: 支持哪些图片格式？**
A: PNG、JPG、JPEG、BMP、GIF、TIFF，建议300 DPI扫描质量。