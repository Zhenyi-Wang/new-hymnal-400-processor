#!/usr/bin/env python3
"""
赞美诗处理流程 - Step 1: 添加网格线和文字检测

本脚本是赞美诗处理流程的第一步，主要功能包括：
1. 遍历读取orig目录中的原始赞美诗图片
2. 在图片上添加网格线（50px细线 + 100px粗线）
3. 标识文字检测区间（用于判断图片是否包含文字内容）
4. 检测指定区域内文字的黑色像素比例
5. 根据检测结果动态调整输出文件名（包含检测状态信息）
6. 支持多进程并行处理，提高处理效率

输出文件：
- 带有网格线的图片保存到grid目录
- 文件名格式：原文件名_黑色像素比例_检测状态（Y/N）.png

使用方法：
- python3 step1_add_grid.py                    # 默认模式，显示检测区间并检测文字
- python3 step1_add_grid.py --no-detection     # 仅添加网格线，不显示检测区间
- python3 step1_add_grid.py --no-text          # 不进行文字检测
- python3 step1_add_grid.py --threshold 15     # 设置文字检测阈值为15%
"""

import os
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing
from config import (
    GRID_CONFIG, IMAGE_PROCESS_CONFIG, DETECTION_REGION, DETECTION_VISUALIZATION,
    DIRECTORIES, get_max_workers, get_batch_size, get_font,
    TEXT_DETECTION
)


def detect_text_in_image(img, region_config=None, threshold=None):
    """
    检测图片指定区域内的黑色像素比例

    Args:
        img: PIL图片对象
        region_config: 区域配置，格式为 (x_start, x_end, y_start, y_end)
        threshold: 判断阈值（百分比）

    Returns:
        dict: 包含黑色像素比例、判断结果等信息
    """
    if region_config is None:
        region_config = DETECTION_REGION

    if threshold is None:
        threshold = TEXT_DETECTION['default_threshold_percent']

    x_start, x_end, y_start, y_end = region_config
    width, height = img.size

    # 检查区域是否超出图片范围
    x_end = min(x_end, width)
    y_end = min(y_end, height)

    if x_start >= width or y_start >= height:
        return {
            'black_ratio': 0.0,
            'has_text': False,
            'region': {
                'x_start': x_start,
                'x_end': x_end,
                'y_start': y_start,
                'y_end': y_end,
                'width': max(0, x_end - x_start),
                'height': max(0, y_end - y_start)
            }
        }

    try:
        # 转换为灰度图
        gray_img = img.convert('L')

        # 裁剪检测区域
        region = gray_img.crop((x_start, y_start, x_end, y_end))

        # 获取像素数据
        pixels = list(region.getdata())

        # 计算黑色像素
        black_threshold = TEXT_DETECTION['black_threshold']
        black_pixels = sum(1 for pixel in pixels if pixel <= black_threshold)
        total_pixels = len(pixels)

        # 计算黑色像素比例
        black_ratio = black_pixels / total_pixels if total_pixels > 0 else 0.0

        # 判断是否有文字
        has_text = black_ratio > (threshold / 100.0)

        return {
            'black_ratio': round(black_ratio * 100, 2),  # 转换为百分比
            'black_pixels': black_pixels,
            'total_pixels': total_pixels,
            'has_text': has_text,
            'region': {
                'x_start': x_start,
                'x_end': x_end,
                'y_start': y_start,
                'y_end': y_end,
                'width': x_end - x_start,
                'height': y_end - y_start
            }
        }

    except Exception as e:
        return {
            'black_ratio': 0.0,
            'has_text': False,
            'error': str(e)
        }


def add_grid_to_image(input_path, output_path, show_detection_region=True,
                      detect_text=True, text_threshold=None):
    """
    给图片添加网格线：50px细线 + 100px加粗线 + 检测区间

    Args:
        input_path: 输入图片路径
        output_path: 输出图片路径
        show_detection_region: 是否显示检测区间
        detect_text: 是否检测文字
        text_threshold: 文字检测阈值（百分比）

    Returns:
        dict: 包含检测结果信息
    """
    try:
        # 打开图片
        img = Image.open(input_path)

        # 转换为RGB模式以确保兼容性
        if img.mode != 'RGB':
            img = img.convert('RGB')

        width, height = img.size

        # 检测文字（在添加网格前进行检测）
        detection_result = None
        if detect_text:
            detection_result = detect_text_in_image(img)

            # 动态调整输出文件名
            base_name, ext = os.path.splitext(os.path.basename(output_path))
            ratio_str = f"{detection_result['black_ratio']:.1f}"
            status = "Y" if detection_result['has_text'] else "N"
            output_path = os.path.join(os.path.dirname(output_path),
                                     f"{base_name}_{ratio_str}_{status}{ext}")

        # 直接在原图上绘制，避免创建新图层提高效率
        draw = ImageDraw.Draw(img)

        # 绘制细线
        for x in range(GRID_CONFIG['fine_line_spacing'], width, GRID_CONFIG['fine_line_spacing']):
            if x % GRID_CONFIG['bold_line_spacing'] != 0:  # 跳过粗线的位置
                draw.line([(x, 0), (x, height)],
                         fill=GRID_CONFIG['fine_line_color'],
                         width=GRID_CONFIG['fine_line_width'])

        for y in range(GRID_CONFIG['fine_line_spacing'], height, GRID_CONFIG['fine_line_spacing']):
            if y % GRID_CONFIG['bold_line_spacing'] != 0:  # 跳过粗线的位置
                draw.line([(0, y), (width, y)],
                         fill=GRID_CONFIG['fine_line_color'],
                         width=GRID_CONFIG['fine_line_width'])

        # 绘制加粗线
        for x in range(GRID_CONFIG['bold_line_spacing'], width, GRID_CONFIG['bold_line_spacing']):
            draw.line([(x, 0), (x, height)],
                     fill=GRID_CONFIG['bold_line_color'],
                     width=GRID_CONFIG['bold_line_width'])

        for y in range(GRID_CONFIG['bold_line_spacing'], height, GRID_CONFIG['bold_line_spacing']):
            draw.line([(0, y), (width, y)],
                     fill=GRID_CONFIG['bold_line_color'],
                     width=GRID_CONFIG['bold_line_width'])

        # 绘制检测区间
        if show_detection_region:
            x_start, x_end, y_start, y_end = DETECTION_REGION

            # 调整区域以确保不超出图片边界
            x_end = min(x_end, width)
            y_end = min(y_end, height)

            if x_start < width and y_start < height:
                # 绘制检测区域边框
                draw.rectangle([(x_start, y_start), (x_end, y_end)],
                             outline=DETECTION_VISUALIZATION['border_color'],
                             width=DETECTION_VISUALIZATION['border_width'])

                # 绘制检测区域填充（半透明）
                overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
                overlay_draw = ImageDraw.Draw(overlay)
                overlay_draw.rectangle([(x_start, y_start), (x_end, y_end)],
                                     fill=DETECTION_VISUALIZATION['fill_color'])

                # 合并图片
                img = Image.alpha_composite(img.convert('RGBA'), overlay)
                img = img.convert('RGB')

                # 添加检测区域标注
                font = get_font()
                draw = ImageDraw.Draw(img)  # 重新创建draw对象，因为图片已被转换

                # 在检测区域上方添加标签
                label = DETECTION_VISUALIZATION['label_text']
                text_bbox = draw.textbbox((0, 0), label, font=font)
                text_width = text_bbox[2] - text_bbox[0]
                text_height = text_bbox[3] - text_bbox[1]

                # 确保标签不超出图片边界
                label_x = max(0, min(x_start, width - text_width))
                label_y = max(0, y_start - text_height - 10)

                # 绘制标签背景
                draw.rectangle([(label_x - 5, label_y - 2),
                             (label_x + text_width + 5, label_y + text_height + 2)],
                             fill=DETECTION_VISUALIZATION['label_bg_color'],
                             outline=DETECTION_VISUALIZATION['border_color'],
                             width=2)

                # 绘制标签文字
                draw.text((label_x, label_y), label,
                         fill=DETECTION_VISUALIZATION['border_color'], font=font)

                # 添加检测区域信息
                info_text = f"Region: ({x_start},{y_start})-({x_end},{y_end})"
                info_y = height - 40
                draw.text((10, info_y), info_text,
                         fill=DETECTION_VISUALIZATION['border_color'], font=font)

        # 绘制切割线（针对无文字图片）
        if detection_result and not detection_result.get('has_text', True):
            cut_position = IMAGE_PROCESS_CONFIG['cut_line_position']
            if cut_position < height:
                draw.line([(0, cut_position), (width, cut_position)],
                         fill=IMAGE_PROCESS_CONFIG['cut_line_color'],
                         width=IMAGE_PROCESS_CONFIG['cut_line_width'])

        # 绘制底部剪切线（针对有文字图片）
        if detection_result and detection_result.get('has_text', False):
            cut_bottom_height = IMAGE_PROCESS_CONFIG['cut_bottom_from_previous']
            if cut_bottom_height > 0 and cut_bottom_height < height:
                # 从图片底部向上计算剪切线位置
                bottom_cut_position = height - cut_bottom_height
                draw.line([(0, bottom_cut_position), (width, bottom_cut_position)],
                         fill=IMAGE_PROCESS_CONFIG['cut_line_color'],
                         width=IMAGE_PROCESS_CONFIG['cut_line_width'])

        # 保存结果（直接保存原图）
        img.save(output_path)
        print(f"已处理: {os.path.basename(input_path)} -> {os.path.basename(output_path)}")

        # 返回检测结果
        result = {
            'input_file': os.path.basename(input_path),
            'output_file': os.path.basename(output_path),
            'detection_result': detection_result
        }
        return result

    except Exception as e:
        print(f"处理 {input_path} 时出错: {e}")
        return {
            'input_file': os.path.basename(input_path),
            'output_file': None,
            'error': str(e),
            'detection_result': None
        }


def process_single_image(args):
    """单个图片处理函数，用于多进程"""
    input_dir, output_dir, filename, show_detection_region, detect_text, text_threshold = args
    input_path = os.path.join(input_dir, filename)
    output_path = os.path.join(output_dir, filename)
    result = add_grid_to_image(input_path, output_path, show_detection_region,
                              detect_text, text_threshold)
    return result


def process_directory(input_dir=None, output_dir=None, show_detection_region=True,
                      detect_text=True, text_threshold=None):
    """
    处理整个目录（多进程优化版本）

    Args:
        input_dir: 输入目录
        output_dir: 输出目录
        show_detection_region: 是否显示检测区间
        detect_text: 是否检测文字
        text_threshold: 文字检测阈值
    """
    # 使用配置文件中的默认目录
    if input_dir is None:
        input_dir = DIRECTORIES['input']
    if output_dir is None:
        output_dir = DIRECTORIES['grid']
    if text_threshold is None:
        text_threshold = TEXT_DETECTION['default_threshold_percent']

    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    # 获取所有图片文件
    from config import FILE_EXTENSIONS
    image_files = [f for f in os.listdir(input_dir)
                   if f.lower().endswith(FILE_EXTENSIONS)]

    print(f"找到 {len(image_files)} 个图片文件")
    if detect_text:
        print(f"文字检测: 开启 (阈值: {text_threshold}%)")
    else:
        print(f"文字检测: 关闭")

    # 使用多进程处理
    cpu_count = get_max_workers()
    print(f"使用 {cpu_count} 个进程进行并行处理")

    # 准备参数
    tasks = [(input_dir, output_dir, filename, show_detection_region, detect_text, text_threshold)
             for filename in image_files]

    # 分批处理以避免内存占用过多
    batch_size = get_batch_size()
    processed_count = 0
    results = []
    text_detected_count = 0

    with ProcessPoolExecutor(max_workers=cpu_count) as executor:
        for i in range(0, len(tasks), batch_size):
            batch_tasks = tasks[i:i+batch_size]
            print(f"正在处理批次 {i//batch_size + 1}/{(len(tasks)-1)//batch_size + 1} ({len(batch_tasks)} 个文件)")

            # 提交任务
            future_to_filename = {
                executor.submit(process_single_image, task): task[2]
                for task in batch_tasks
            }

            # 等待完成
            for future in as_completed(future_to_filename):
                try:
                    result = future.result()
                    results.append(result)
                    processed_count += 1

                    # 统计检测结果
                    if (detect_text and result.get('detection_result') and
                        result['detection_result'].get('has_text')):
                        text_detected_count += 1

                except Exception as e:
                    print(f"处理文件时出错: {e}")

    # 输出统计结果
    print(f"\n处理完成！共处理了 {processed_count} 个图片文件")
    if detect_text:
        print(f"检测到文字: {text_detected_count} 张图片")
        print(f"未检测到文字: {processed_count - text_detected_count} 张图片")
        if processed_count > 0:
            print(f"文字检测率: {text_detected_count/processed_count*100:.1f}%")

    return results


if __name__ == "__main__":
    import sys

    # 检查命令行参数
    show_detection_region = True
    detect_text = True
    text_threshold = None

    for i, arg in enumerate(sys.argv[1:], 1):
        if arg.lower() in ['--no-detection', '--no-region', '--n']:
            show_detection_region = False
        elif arg.lower() in ['--no-text']:
            detect_text = False
        elif arg.lower() in ['--threshold', '-t'] and i+1 < len(sys.argv):
            try:
                text_threshold = float(sys.argv[i+1])
                sys.argv.pop(i+1)  # 移除阈值参数
            except ValueError:
                print(f"错误: 无效的阈值参数 {sys.argv[i+1]}")
                sys.exit(1)
        elif arg.lower() in ['--help', '-h']:
            print("用法: python3 add_grid.py [选项]")
            print("选项:")
            print("  --no-detection, -n     不显示检测区间")
            print("  --no-text              不进行文字检测")
            print("  --threshold, -t <值>   设置文字检测阈值 (百分比)")
            print("  --help, -h             显示帮助信息")
            sys.exit(0)

    print(f"处理模式: {'显示检测区间' if show_detection_region else '仅显示网格线'}")
    if detect_text:
        print(f"文字检测: 开启 (阈值: {text_threshold or TEXT_DETECTION['default_threshold_percent']}%)")
    else:
        print(f"文字检测: 关闭")
    print(f"检测区域: 横向{DETECTION_REGION[0]}-{DETECTION_REGION[1]}px, 纵向{DETECTION_REGION[2]}-{DETECTION_REGION[3]}px")

    results = process_directory(
        show_detection_region=show_detection_region,
        detect_text=detect_text,
        text_threshold=text_threshold
    )