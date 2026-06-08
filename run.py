#!/usr/bin/env python3
# 网易云音乐数据分析平台 - 统一启动脚本

import os
import sys
import subprocess
import time
from pathlib import Path

def check_dependencies():
    """检查依赖是否已安装"""
    print("检查依赖包...")
    
    required_packages = [
        'streamlit', 'pandas', 'requests', 'jieba', 'snownlp'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"✗ {package}")
    
    if missing_packages:
        print(f"\n缺少以下依赖包: {', '.join(missing_packages)}")
        install = input("是否自动安装? (y/n): ").lower().strip()
        if install == 'y':
            print("正在安装依赖包...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("依赖安装完成！")
        else:
            print("请手动安装依赖包: pip install " + " ".join(missing_packages))
            sys.exit(1)
    else:
        print("所有依赖包已安装！")

def init_database():
    """初始化数据库"""
    print("\n初始化数据库...")
    
    # 确保数据目录存在
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    
    # 初始化SQLite数据库
    from database.sqlite_init import init_sqlite_database
    db_path = init_sqlite_database()
    
    # 检查是否有数据
    import sqlite3
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) FROM comments')
    comment_count = cursor.fetchone()[0]
    
    if comment_count == 0:
        print("数据库为空，是否生成演示数据？")
        generate_demo = input("生成演示数据? (y/n): ").lower().strip()
        if generate_demo == 'y':
            from demo_data_generator import generate_demo_data
            generate_demo_data()
            print("演示数据生成完成！")
        else:
            print("您可以选择稍后手动导入数据。")
    else:
        print(f"数据库已包含 {comment_count} 条评论数据")
    
    conn.close()

def start_web_app():
    """启动Web应用"""
    print("\n启动网易云音乐数据分析平台...")
    print("应用将在浏览器中打开，请稍候...")
    
    # 切换到数据可视化目录
    os.chdir('data_visualization')
    
    # 启动Streamlit应用
    try:
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'app.py',
            '--server.port', '8501',
            '--server.headless', 'false',
            '--browser.serverAddress', 'localhost'
        ])
    except KeyboardInterrupt:
        print("\n应用已停止")
    except Exception as e:
        print(f"启动应用时出错: {e}")

def main():
    """主函数"""
    print("=" * 60)
    print("网易云音乐大数据分析平台")
    print("=" * 60)
    
    # 检查是否在项目根目录
    current_dir = Path.cwd()
    if current_dir.name != 'Simplified_Netease_Project':
        print("请在项目根目录运行此脚本")
        sys.exit(1)
    
    # 执行启动流程
    check_dependencies()
    init_database()
    start_web_app()

if __name__ == "__main__":
    main()