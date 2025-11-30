#!/usr/bin/env python3
"""
赞美诗处理流程 - Step 5: Web校对工具 (一体化版本)

本脚本是赞美诗处理流程的第五步，提供一个完整的Web校对界面，包含前端和后端功能。
主要功能包括：
1. 内嵌Web服务器，提供校对界面的API请求
2. 读取merge目录的歌谱图片和extract目录的JSON数据
3. 提供可视化校对界面，左右分栏显示
4. 支持数据的查看、编辑和保存功能
5. 提供导航功能（前一篇、后一篇、跳转）
6. 实时保存修改到JSON文件

使用方法：
- python3 step5_proofreader.py                    # 启动Web服务器（默认端口8080）
- python3 step5_proofreader.py --port 9000        # 指定端口启动
- python3 step5_proofreader.py --host 0.0.0.0     # 允许外部访问
- python3 step5_proofreader.py --debug            # 启用调试模式
- python3 step5_proofreader.py --help             # 显示帮助信息

启动后访问：http://localhost:8080/

环境要求：
- Python 3.7+
- Flask (pip install flask)
"""

import os
import sys
import json
import re
import argparse
from datetime import datetime
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory, send_file, session
from config import DIRECTORIES

# 创建Flask应用
app = Flask(__name__)
app.secret_key = 'hymnal-processor-secret-key'  # 用于session安全

def load_html_template():
    """加载HTML模板文件"""
    try:
        template_path = os.path.join(os.path.dirname(__file__), 'step5_template.html')
        with open(template_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"错误: 无法加载HTML模板文件: {e}")
        return None

# 工具函数
def get_sorted_files():
    """获取排序后的文件列表"""
    extract_dir = DIRECTORIES['extract']
    if not os.path.exists(extract_dir):
        return []

    files = []
    for filename in os.listdir(extract_dir):
        if filename.endswith('_structured.json'):
            # 提取数字部分用于排序
            match = re.match(r'(\d+)_structured\.json', filename)
            if match:
                files.append(filename)

    # 按数字排序
    files.sort(key=lambda x: int(re.match(r'(\d+)_structured\.json', x).group(1)))
    return files

def load_json_data(filename):
    """加载JSON数据"""
    extract_dir = DIRECTORIES['extract']
    file_path = os.path.join(extract_dir, filename)

    if not os.path.exists(file_path):
        return None

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"读取JSON文件失败 {file_path}: {e}")
        return None

def save_json_data(filename, data):
    """保存JSON数据"""
    extract_dir = DIRECTORIES['extract']
    file_path = os.path.join(extract_dir, filename)

    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"保存JSON文件失败 {file_path}: {e}")
        return False

def get_image_path(filename):
    """获取对应的图片路径"""
    # 从JSON文件名提取编号
    match = re.match(r'(\d+)_structured\.json', filename)
    if not match:
        return None

    index = match.group(1).zfill(3)  # 补零到3位
    merge_dir = DIRECTORIES['merge']
    image_path = os.path.join(merge_dir, f"{index}.png")

    # 如果不存在，尝试其他可能的扩展名
    if not os.path.exists(image_path):
        for ext in ['.jpg', '.jpeg']:
            image_path = os.path.join(merge_dir, f"{index}{ext}")
            if os.path.exists(image_path):
                break
        else:
            image_path = None

    return image_path

def get_progress_file():
    """获取进度文件路径"""
    progress_dir = os.path.join(os.path.dirname(__file__), 'progress')
    os.makedirs(progress_dir, exist_ok=True)
    return os.path.join(progress_dir, 'current_progress.json')

def load_progress():
    """加载当前进度"""
    try:
        progress_file = get_progress_file()
        if os.path.exists(progress_file):
            with open(progress_file, 'r', encoding='utf-8') as f:
                progress = json.load(f)
                return progress.get('current_index', 1)
        return 1
    except Exception:
        return 1

def save_progress(index):
    """保存当前进度"""
    try:
        progress_file = get_progress_file()
        progress = {'current_index': index, 'timestamp': str(datetime.now())}
        with open(progress_file, 'w', encoding='utf-8') as f:
            json.dump(progress, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False

# Flask路由
@app.route('/')
def index():
    """主页面"""
    template = load_html_template()
    if template:
        return template
    else:
        return "错误: 无法加载HTML模板", 500

@app.route('/api/files')
def get_files():
    """获取文件列表"""
    try:
        files = get_sorted_files()
        return jsonify({
            'success': True,
            'files': files,
            'total': len(files)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/data/<filename>')
def get_data(filename):
    """获取指定文件的数据"""
    try:
        # 安全检查文件名
        if not re.match(r'^\d+_structured\.json$', filename):
            return jsonify({
                'success': False,
                'error': '无效的文件名'
            }), 400

        data = load_json_data(filename)
        if data is None:
            return jsonify({
                'success': False,
                'error': '文件不存在或读取失败'
            }), 404

        return jsonify({
            'success': True,
            'data': data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/image/<filename>')
def get_image(filename):
    """获取指定文件对应的图片"""
    try:
        # 从JSON文件名推断图片文件名
        json_match = re.match(r'(\d+)_structured\.json$', filename)
        if not json_match:
            return jsonify({'error': '无效的文件名'}), 400

        index = json_match.group(1)

        # 尝试不同的图片文件名格式
        merge_dir = DIRECTORIES['merge']
        possible_names = [
            f"{index.zfill(3)}.png",
            f"{index}.png",
            f"{index.zfill(3)}.jpg",
            f"{index}.jpg"
        ]

        for image_name in possible_names:
            image_path = os.path.join(merge_dir, image_name)
            if os.path.exists(image_path):
                return send_from_directory(merge_dir, image_name)

        return jsonify({'error': '图片文件不存在'}), 404

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/save/<filename>', methods=['POST'])
def save_data(filename):
    """保存数据到文件"""
    try:
        # 安全检查文件名
        if not re.match(r'^\d+_structured\.json$', filename):
            return jsonify({
                'success': False,
                'error': '无效的文件名'
            }), 400

        data = request.get_json()
        if not data:
            return jsonify({
                'success': False,
                'error': '请求数据为空'
            }), 400

        success = save_json_data(filename, data)
        if success:
            return jsonify({
                'success': True,
                'message': '保存成功'
            })
        else:
            return jsonify({
                'success': False,
                'error': '保存失败'
            }), 500

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats')
def get_stats():
    """获取统计信息"""
    try:
        files = get_sorted_files()
        total = len(files)

        # 统计有效数据
        valid_count = 0
        for filename in files:
            data = load_json_data(filename)
            if data and data.get('title') and data.get('lyrics'):
                valid_count += 1

        return jsonify({
            'success': True,
            'total_files': total,
            'valid_files': valid_count,
            'invalid_files': total - valid_count,
            'completion_rate': (valid_count / total * 100) if total > 0 else 0
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/progress', methods=['GET'])
def get_progress():
    """获取当前进度"""
    try:
        current_index = load_progress()
        return jsonify({
            'success': True,
            'current_index': current_index
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/progress', methods=['POST'])
def set_progress():
    """设置当前进度"""
    try:
        data = request.get_json()
        if not data or 'current_index' not in data:
            return jsonify({
                'success': False,
                'error': '缺少current_index参数'
            }), 400

        current_index = int(data['current_index'])
        success = save_progress(current_index)

        if success:
            return jsonify({
                'success': True,
                'message': '进度保存成功'
            })
        else:
            return jsonify({
                'success': False,
                'error': '进度保存失败'
            }), 500
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 7):
        print("错误: 需要Python 3.7或更高版本")
        print(f"当前版本: {sys.version}")
        return False
    return True

def check_dependencies():
    """检查并安装依赖"""
    print("检查依赖包...")

    try:
        import flask
        print("✓ Flask已安装")
    except ImportError:
        print("正在安装Flask...")
        try:
            import subprocess
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'flask>=2.0.0'])
            print("✓ Flask安装成功")
        except subprocess.CalledProcessError:
            print("错误: Flask安装失败，请手动运行: pip3 install flask>=2.0.0")
            return False

    return True

def check_directories():
    """检查必要的目录和文件"""
    # 检查merge目录
    merge_dir = DIRECTORIES['merge']
    if not os.path.exists(merge_dir):
        print(f"错误: merge目录不存在: {merge_dir}")
        print("请先运行 step2_merge_sheets.py")
        return False

    # 检查extract目录
    extract_dir = DIRECTORIES['extract']
    if not os.path.exists(extract_dir):
        print(f"错误: extract目录不存在: {extract_dir}")
        print("请先运行 step3_extract_hymn_structured.py")
        return False

    # 检查数据文件
    json_files = list(Path(extract_dir).glob("*_structured.json"))
    if not json_files:
        print(f"错误: extract目录中没有找到结构化JSON文件")
        print("请先运行 step3_extract_hymn_structured.py 生成数据")
        return False

    print(f"找到 {len(json_files)} 个文件待校对")
    return True

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='赞美诗校对工具 (一体化版本)')
    parser.add_argument('--host', default='127.0.0.1', help='服务器主机 (默认: 127.0.0.1)')
    parser.add_argument('--port', type=int, default=8080, help='服务器端口 (默认: 8080)')
    parser.add_argument('--debug', action='store_true', help='启用调试模式')
    parser.add_argument('--skip-deps', action='store_true', help='跳过依赖检查')

    args = parser.parse_args()

    print("=== 赞美诗校对工具 (一体化版本) ===")

    # 检查Python版本
    if not check_python_version():
        sys.exit(1)

    # 检查依赖
    if not args.skip_deps and not check_dependencies():
        sys.exit(1)

    # 检查目录和文件
    if not check_directories():
        sys.exit(1)

    # 检查HTML模板文件
    template_path = os.path.join(os.path.dirname(__file__), 'step5_template.html')
    if not os.path.exists(template_path):
        print(f"错误: HTML模板文件不存在: {template_path}")
        sys.exit(1)

    # 启动服务器
    print(f"\n服务器启动中...")
    print(f"访问地址: http://{args.host}:{args.port}/")
    print(f"按 Ctrl+C 停止服务器")
    print("=" * 50)

    try:
        app.run(host=args.host, port=args.port, debug=args.debug)
    except KeyboardInterrupt:
        print("\n服务器已停止")

if __name__ == '__main__':
    main()