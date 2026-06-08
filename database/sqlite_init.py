# SQLite数据库初始化脚本
import sqlite3
import os
from pathlib import Path

def init_sqlite_database():
    """初始化SQLite数据库"""
    # 确保数据目录存在
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    
    db_path = data_dir / 'netease_data.db'
    
    # 连接数据库
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 创建评论表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            song_id VARCHAR(20) NOT NULL,
            song_name VARCHAR(255) NOT NULL,
            user_id VARCHAR(20) NOT NULL,
            user_name VARCHAR(100) NOT NULL,
            comment TEXT NOT NULL,
            likes INTEGER DEFAULT 0,
            comment_time DATETIME NOT NULL,
            create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 创建分析结果表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analysis_result (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            song_id VARCHAR(20) NOT NULL,
            song_name VARCHAR(255) NOT NULL,
            sentiment_score REAL DEFAULT 0,
            hot_words TEXT,
            cluster_label INTEGER DEFAULT 0,
            create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 创建推荐表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id VARCHAR(20) NOT NULL,
            recommended_song_id VARCHAR(20) NOT NULL,
            recommended_song_name VARCHAR(255) NOT NULL,
            score REAL DEFAULT 0,
            create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 创建索引
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_comments_song_id ON comments(song_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_comments_user_id ON comments(user_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_analysis_song_id ON analysis_result(song_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_recommendations_user_id ON recommendations(user_id)')
    
    conn.commit()
    conn.close()
    
    print(f"SQLite数据库初始化完成: {db_path}")
    return str(db_path)

if __name__ == "__main__":
    init_sqlite_database()