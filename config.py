#!/usr/bin/env python3
"""
配置文件
统一管理所有脚本的参数
"""

# 网格线配置
GRID_CONFIG = {
    'fine_line_spacing': 50,  # 细线间距(px)
    'bold_line_spacing': 100,  # 粗线间距(px)
    'fine_line_color': (128, 128, 128),  # 细线颜色(灰色)
    'bold_line_color': (0, 0, 0),  # 粗线颜色(黑色)
    'fine_line_width': 1,  # 细线宽度
    'bold_line_width': 3,  # 粗线宽度
}

# 图片处理配置
IMAGE_PROCESS_CONFIG = {
    # 切割线配置
    'cut_line_position': 600,  # 切割线位置(px)
    'cut_line_color': (0, 0, 255),  # 切割线颜色(蓝色)
    'cut_line_width': 3,  # 切割线宽度
  
    # 拼接配置
    'cut_bottom_from_previous': 200,  # 从前一张图片底部剪切的高度(px)
    'apply_bottom_cut_to_all': True,  # 是否对所有图片应用底部剪切（包括单独的有文字图片）

  }

# 检测区域配置
DETECTION_REGION = (1300, 1800, 300, 500)  # (x_start, x_end, y_start, y_end)

# 检测区域可视化配置
DETECTION_VISUALIZATION = {
    'border_color': (255, 0, 0),  # 边框颜色(红色)
    'border_width': 4,  # 边框宽度
    'fill_color': (255, 0, 0, 30),  # 填充颜色(半透明红色)
    'label_text': 'Detection Region',  # 标签文字
    'font_size': 24,  # 字体大小
    'label_bg_color': (255, 255, 255),  # 标签背景颜色
}

# 文字检测配置
TEXT_DETECTION = {
    'black_threshold': 50,  # 黑色像素阈值(灰度值 <= 50 认为是黑色)
    'default_threshold_percent': 5,  # 默认判断阈值(百分比)
    'target_images_with_text': 401,  # 预期有标题的图片数量（阿们颂有2页）
}

# 目录配置
DIRECTORIES = {
    'input': 'orig',  # 原始图片目录
    'grid': 'grid',  # 网格输出目录
    'merge': 'merge',  # 合并输出目录
    'extract': 'extract',  # 提取数据输出目录
    'text': 'text',  # 文本文件输出目录
}

# 多进程配置
PROCESSING = {
    'max_workers': None,  # 最大进程数，None表示自动检测(不超过8)
    'batch_size': None,  # 批处理大小，None表示自动计算
}

# 文件类型配置
FILE_EXTENSIONS = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff')

# 字体配置
FONT_CONFIG = {
    'primary_font': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    'fallback_font': 'arial.ttf',
}

# 统计分析配置
ANALYSIS = {
    'percentiles': [10, 25, 50, 75, 90, 95],  # 主要百分位数
    'distribution_bins': 1,  # 分布图bin大小(百分比)
}

# 输出配置
OUTPUT = {
    'dpi': 300,  # 图片输出DPI
    'image_format': 'PNG',  # 图片格式
    'json_indent': 2,  # JSON缩进
}

def get_max_workers():
    """获取最大进程数"""
    import multiprocessing
    max_workers = PROCESSING['max_workers']
    if max_workers is None:
        return min(multiprocessing.cpu_count(), 8)
    return max_workers

def get_batch_size():
    """获取批处理大小"""
    max_workers = get_max_workers()
    batch_size = PROCESSING['batch_size']
    if batch_size is None:
        return max_workers * 10
    return batch_size

def get_font():
    """获取字体"""
    from PIL import ImageFont
    try:
        return ImageFont.truetype(FONT_CONFIG['primary_font'], DETECTION_VISUALIZATION['font_size'])
    except:
        try:
            return ImageFont.truetype(FONT_CONFIG['fallback_font'], DETECTION_VISUALIZATION['font_size'])
        except:
            return ImageFont.load_default()