#!/usr/bin/env python3
"""
赞美诗处理流程 - Step 2: 合并图片和分割处理

本脚本是赞美诗处理流程的第二步，主要功能包括：
1. 分析orig目录中的图片，检测每张图片是否包含文字内容
2. 将没有文字的图片按切割线分割，取下半部分
3. 将分割后的下半部分拼接到前一张有文字的图片上
4. 对前一张有文字的图片应用底部剪切，为拼接腾出空间
5. 生成最终合并的图片文件，保存到merge目录
6. 支持预览模式，可以查看拼接计划而不实际处理

处理逻辑：
- 识别有文字的图片作为基础图片
- 收集后续连续的无文字图片
- 将无文字图片按切割线分割，保留下半部分内容
- 垂直拼接所有部分，生成最终图片
- 输出文件按顺序编号：001.png, 002.png...

使用方法：
- python3 step2_merge_sheets.py                    # 正常处理模式
- python3 step2_merge_sheets.py --preview          # 预览拼接计划
- python3 step2_merge_sheets.py --cut-bottom 150   # 设置底部剪切高度为150px
- python3 step2_merge_sheets.py --input orig       # 指定输入目录
- python3 step2_merge_sheets.py --output merge     # 指定输出目录
"""

import os
import re
from PIL import Image
from config import IMAGE_PROCESS_CONFIG, FILE_EXTENSIONS, DIRECTORIES


def extract_number_from_filename(filename):
    """从文件名中提取数字，处理2位和3位数字的情况"""
    # 匹配文件名中的数字部分，如 Img52-52.png 中的 52-52
    match = re.search(r'(\d+)(?:-(\d+))?', filename)
    if match:
        main_num = int(match.group(1))
        sub_num = int(match.group(2)) if match.group(2) else main_num
        return main_num, sub_num
    return 0, 0


def sort_files_natural(filenames):
    """自然排序文件名，处理数字的2位和3位情况"""
    def sort_key(filename):
        main_num, sub_num = extract_number_from_filename(filename)
        return (main_num, sub_num)

    return sorted(filenames, key=sort_key)


def split_image_by_cutline(img, cut_position):
    """
    按切割线位置分割图片

    Args:
        img: PIL图片对象
        cut_position: 切割线位置（从顶部开始的像素位置）

    Returns:
        tuple: (上半部分图片, 下半部分图片)
    """
    width, height = img.size

    # 确保切割线位置有效
    cut_position = max(1, min(cut_position, height - 1))

    # 分割图片
    top_part = img.crop((0, 0, width, cut_position))
    bottom_part = img.crop((0, cut_position, width, height))

    return top_part, bottom_part


def cut_bottom_from_image(img, cut_height):
    """
    从图片底部剪切指定高度

    Args:
        img: PIL图片对象
        cut_height: 从底部剪切的高度

    Returns:
        PIL.Image: 剪切后的图片
    """
    width, height = img.size

    # 确保剪切高度有效
    cut_height = max(0, min(cut_height, height - 1))

    # 剪切图片
    new_height = height - cut_height
    cropped_img = img.crop((0, 0, width, new_height))

    return cropped_img


def merge_images_vertically(images):
    """
    垂直拼接多张图片

    Args:
        images: PIL图片对象列表

    Returns:
        PIL.Image: 拼接后的图片
    """
    if not images:
        return None

    # 计算总高度和最大宽度
    total_height = sum(img.size[1] for img in images)
    max_width = max(img.size[0] for img in images)

    # 创建新图片
    merged_img = Image.new('RGB', (max_width, total_height), (255, 255, 255))

    # 拼接图片
    y_offset = 0
    for img in images:
        # 居中放置图片
        x_offset = (max_width - img.size[0]) // 2
        merged_img.paste(img, (x_offset, y_offset))
        y_offset += img.size[1]

    return merged_img


def process_and_merge_images(input_dir=None, output_dir=None, cut_position=None, cut_bottom_height=None):
    """
    处理图片：将有文字图片和后续无文字图片拼接

    Args:
        input_dir: 输入目录
        output_dir: 输出目录
        cut_position: 切割线位置
        cut_bottom_height: 从前一张图片底部剪切的高度
    """
    # 使用默认值
    if input_dir is None:
        input_dir = 'orig'
    if output_dir is None:
        output_dir = DIRECTORIES['merge']
    if cut_position is None:
        cut_position = IMAGE_PROCESS_CONFIG['cut_line_position']
    if cut_bottom_height is None:
        cut_bottom_height = IMAGE_PROCESS_CONFIG['cut_bottom_from_previous']

    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    # 获取所有图片文件
    image_files = [f for f in os.listdir(input_dir)
                   if f.lower().endswith(FILE_EXTENSIONS)]

    if not image_files:
        print(f"在目录 {input_dir} 中没有找到图片文件")
        return

    # 自然排序文件
    sorted_files = sort_files_natural(image_files)

    print(f"找到 {len(sorted_files)} 个图片文件")
    print(f"切割线位置: {cut_position}px")
    print(f"前一张图片底部剪切: {cut_bottom_height}px")
    print(f"输出目录: {output_dir}")
    print(f"正在分析图片内容，检测文字...")

    # 导入文字检测函数
    from step1_add_grid import detect_text_in_image
    from config import DETECTION_REGION, TEXT_DETECTION

    # 分析所有图片，检测是否有文字
    has_text_files = []

    for i, filename in enumerate(sorted_files, 1):
        print(f"分析中: {filename} ({i}/{len(sorted_files)})")

        img_path = os.path.join(input_dir, filename)
        try:
            img = Image.open(img_path)
            detection_result = detect_text_in_image(img, DETECTION_REGION, TEXT_DETECTION['default_threshold_percent'])

            has_text_files.append({
                'filename': filename,
                'has_text': detection_result['has_text'],
                'ratio': detection_result['black_ratio'],
                'detection_result': detection_result
            })

            status = "有文字" if detection_result['has_text'] else "无文字"
            print(f"  -> {status} (黑色像素比例: {detection_result['black_ratio']}%)")

        except Exception as e:
            print(f"  -> 错误: {e}")
            has_text_files.append({
                'filename': filename,
                'has_text': True,  # 出错时默认认为有文字
                'ratio': 0.0,
                'detection_result': None
            })

    print(f"\n开始处理和拼接图片...")

    # 处理和拼接图片
    final_count = 0
    i = 0

    while i < len(has_text_files):
        current_file = has_text_files[i]

        if current_file['has_text']:
            # 打开当前有文字的图片
            current_img_path = os.path.join(input_dir, current_file['filename'])
            try:
                current_img = Image.open(current_img_path)

                # 对前一张图片应用底部剪切
                if cut_bottom_height > 0:
                    original_height = current_img.size[1]
                    current_img = cut_bottom_from_image(current_img, cut_bottom_height)
                    new_height = current_img.size[1]
                    print(f"  剪切前一张图片: {original_height}px -> {new_height}px")

                # 收集后续的无文字图片
                merge_images = [current_img]
                j = i + 1
                merged_count = 0

                while j < len(has_text_files) and not has_text_files[j]['has_text']:
                    # 处理无文字图片
                    no_text_file = has_text_files[j]
                    no_text_img_path = os.path.join(input_dir, no_text_file['filename'])

                    try:
                        no_text_img = Image.open(no_text_img_path)
                        # 按切割线分割图片
                        _, bottom_part = split_image_by_cutline(no_text_img, cut_position)
                        merge_images.append(bottom_part)
                        merged_count += 1
                        print(f"  拼接: {no_text_file['filename']} (比例: {no_text_file['ratio']}%)")
                    except Exception as e:
                        print(f"  错误: 处理 {no_text_file['filename']} 时出错: {e}")

                    j += 1

                # 保存拼接结果
                final_count += 1
                output_filename = f"{final_count:03d}.png"
                output_path = os.path.join(output_dir, output_filename)

                if len(merge_images) > 1:
                    merged_img = merge_images_vertically(merge_images)
                    merged_img.save(output_path)
                    print(f"生成: {output_filename} (来源: {current_file['filename']} + {merged_count} 张无文字图片)")
                else:
                    current_img.save(output_path)
                    print(f"生成: {output_filename} (来源: {current_file['filename']})")

                i = j  # 跳过已处理的无文字图片

            except Exception as e:
                print(f"错误: 处理 {current_file['filename']} 时出错: {e}")
                i += 1
        else:
            # 跳过连续的无文字图片（会被前面的有文字图片处理）
            print(f"跳过: {current_file['filename']} (无文字，将被前面图片处理)")
            i += 1

    print(f"\n处理完成！共生成 {final_count} 张最终图片")


def preview_merge_plan(input_dir=None):
    """
    预览拼接计划，不实际处理图片

    Args:
        input_dir: 输入目录
    """
    if input_dir is None:
        input_dir = 'orig'

    # 获取所有图片文件
    image_files = [f for f in os.listdir(input_dir)
                   if f.lower().endswith(FILE_EXTENSIONS)]

    if not image_files:
        print(f"在目录 {input_dir} 中没有找到图片文件")
        return

    sorted_files = sort_files_natural(image_files)

    print("预览拼接计划:")
    print("=" * 80)
    print(f"输入目录: {input_dir}")
    print(f"找到 {len(sorted_files)} 个图片文件")
    print("正在分析图片内容...")

    # 导入文字检测函数
    from step1_add_grid import detect_text_in_image
    from config import DETECTION_REGION, TEXT_DETECTION

    # 分析所有图片，检测是否有文字
    has_text_files = []

    for i, filename in enumerate(sorted_files, 1):
        print(f"分析中: {filename} ({i}/{len(sorted_files)})")

        img_path = os.path.join(input_dir, filename)
        try:
            img = Image.open(img_path)
            detection_result = detect_text_in_image(img, DETECTION_REGION, TEXT_DETECTION['default_threshold_percent'])

            has_text_files.append({
                'filename': filename,
                'has_text': detection_result['has_text'],
                'ratio': detection_result['black_ratio']
            })

            status = "有文字" if detection_result['has_text'] else "无文字"
            print(f"  -> {status} (黑色像素比例: {detection_result['black_ratio']}%)")

        except Exception as e:
            print(f"  -> 错误: {e}")
            has_text_files.append({
                'filename': filename,
                'has_text': True,
                'ratio': 0.0
            })

    print(f"\n拼接计划:")
    print("-" * 80)

    final_count = 0
    i = 0

    while i < len(has_text_files):
        current_file = has_text_files[i]

        if current_file['has_text']:
            final_count += 1
            merge_count = 0
            j = i + 1

            while j < len(has_text_files) and not has_text_files[j]['has_text']:
                merge_count += 1
                j += 1

            if merge_count > 0:
                print(f"{final_count:03d}.png: {current_file['filename']} + {merge_count} 张无文字图片")
                # 显示将被拼接的文件
                for k in range(i+1, j):
                    print(f"         └─ {has_text_files[k]['filename']} ({has_text_files[k]['ratio']}%)")
            else:
                print(f"{final_count:03d}.png: {current_file['filename']} (单独)")

            i = j
        else:
            i += 1

    print("=" * 80)
    print(f"预计生成 {final_count} 张最终图片")


if __name__ == "__main__":
    import sys

    # 检查命令行参数
    input_dir = None
    output_dir = None
    preview_only = False
    cut_bottom_height = None

    for i, arg in enumerate(sys.argv[1:], 1):
        if arg.lower() in ['--preview', '-p']:
            preview_only = True
        elif arg.lower() in ['--input', '-i'] and i+1 < len(sys.argv):
            input_dir = sys.argv[i+1]
            sys.argv.pop(i+1)
        elif arg.lower() in ['--output', '-o'] and i+1 < len(sys.argv):
            output_dir = sys.argv[i+1]
            sys.argv.pop(i+1)
        elif arg.lower() in ['--cut-bottom', '-b'] and i+1 < len(sys.argv):
            try:
                cut_bottom_height = int(sys.argv[i+1])
                sys.argv.pop(i+1)
            except ValueError:
                print(f"错误: 无效的底部剪切参数 {sys.argv[i+1]}")
                sys.exit(1)
        elif arg.lower() in ['--help', '-h']:
            print("用法: python3 final_merge.py [选项]")
            print("选项:")
            print("  --preview, -p         仅预览拼接计划，不实际处理")
            print("  --input, -i <目录>    指定输入目录（默认: orig）")
            print("  --output, -o <目录>   指定输出目录（默认: final）")
            print("  --cut-bottom, -b <值> 从前一张图片底部剪切的高度（像素，默认: 200）")
            print("  --help, -h            显示帮助信息")
            sys.exit(0)

    if preview_only:
        preview_merge_plan(input_dir)
    else:
        process_and_merge_images(input_dir, output_dir, cut_bottom_height=cut_bottom_height)