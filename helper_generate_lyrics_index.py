#!/usr/bin/env python3
"""
从extract目录中读取所有JSON文件，生成歌词索引JSON文件
"""

import json
import os
import re
from pathlib import Path


def natural_sort_key(text):
    """自然排序，支持数字的正确排序"""
    # 确保text是字符串类型
    if not isinstance(text, str):
        text = str(text)
    return [int(c) if c.isdigit() else c for c in re.split(r'(\d+)', text)]


def extract_lyrics_index():
    """从extract目录生成歌词索引JSON"""

    extract_dir = Path("extract")
    if not extract_dir.exists():
        print(f"错误：找不到目录 {extract_dir}")
        return

    # 获取所有JSON文件并自然排序
    json_files = sorted(extract_dir.glob("*.json"), key=natural_sort_key)

    lyrics_index = {}

    print(f"开始处理 {len(json_files)} 个JSON文件...")

    for json_file in json_files:
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # 提取编号和歌词
            hymn_number = data.get('index', '')
            lyrics = data.get('lyrics', '')

            if hymn_number and lyrics:
                lyrics_index[hymn_number] = lyrics
                print(f"✓ 处理文件: {json_file.name} -> {hymn_number}")
            else:
                print(f"✗ 跳过文件: {json_file.name} (缺少必要数据)")

        except Exception as e:
            print(f"✗ 处理文件 {json_file.name} 时出错: {e}")

    # 保存结果到文件
    output_file = "lyrics_index.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(lyrics_index, f, ensure_ascii=False, indent=2)

    print(f"\n完成！生成歌词索引文件: {output_file}")
    print(f"共收录 {len(lyrics_index)} 首赞美诗歌词")

    return lyrics_index


def main():
    """主函数"""
    print("=== 生成歌词索引 ===")
    lyrics_index = extract_lyrics_index()

    if lyrics_index:
        print("\n前5首预览:")
        for i, (number, lyrics) in enumerate(lyrics_index.items()):
            if i >= 5:
                break
            print(f"\n{number}:")
            # 只显示前100个字符作为预览
            preview = lyrics[:100] + "..." if len(lyrics) > 100 else lyrics
            print(preview)


if __name__ == "__main__":
    main()