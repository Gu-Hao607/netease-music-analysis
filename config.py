# 配置文件 - 统一管理数据库连接和项目设置
import os

class Config:
    # 数据库配置 - 使用SQLite替代MySQL，避免外部依赖
    DATABASE_TYPE = os.getenv('DATABASE_TYPE', 'sqlite')  # sqlite 或 mysql
    
    # SQLite配置
    SQLITE_DB_PATH = os.getenv('SQLITE_DB_PATH', 'netease_data.db')
    
    # MySQL配置（可选）
    MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_PORT = int(os.getenv('MYSQL_PORT', '3306'))
    MYSQL_USER = os.getenv('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '123456')
    MYSQL_DATABASE = os.getenv('MYSQL_DATABASE', 'netease_db')
    
    # 应用配置
    STREAMLIT_PORT = int(os.getenv('STREAMLIT_PORT', '8501'))
    
    # 数据文件路径
    DATA_DIR = os.getenv('DATA_DIR', 'data')
    
    @classmethod
    def get_db_config(cls):
        """获取数据库配置"""
        if cls.DATABASE_TYPE == 'sqlite':
            return {
                'type': 'sqlite',
                'path': cls.SQLITE_DB_PATH
            }
        else:
            return {
                'type': 'mysql',
                'host': cls.MYSQL_HOST,
                'port': cls.MYSQL_PORT,
                'user': cls.MYSQL_USER,
                'password': cls.MYSQL_PASSWORD,
                'database': cls.MYSQL_DATABASE,
                'charset': 'utf8mb4'
            }

config = Config()