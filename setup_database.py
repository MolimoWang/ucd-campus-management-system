from sqlalchemy_utils import database_exists, create_database
from sqlalchemy import create_engine
import config  # 确保 config 模块中定义了 SQLALCHEMY_DATABASE_URI 和其他数据库连接变量
import os
import subprocess

# 从 config 中获取数据库 URI
DATABASE_URI = config.SQLALCHEMY_DATABASE_URI
SQL_FILE_PATH = os.path.join(os.path.dirname(__file__), 'stage3.sql')  # sql 文件的路径


def create_database_if_not_exists():
    engine = create_engine(DATABASE_URI)
    # 检查数据库是否存在
    if not database_exists(engine.url):
        print(f"数据库 '{config.DATABASE}' 不存在，正在创建数据库...")
        create_database(engine.url)
        print(f"数据库 '{config.DATABASE}' 创建成功。")
        reset_database()
    else:
        print(f"数据库 '{config.DATABASE}' 已存在，正在重置数据库结构和数据...")
        reset_database()


def reset_database():
    # 通过执行 SQL 文件重置数据库
    if os.path.exists(SQL_FILE_PATH):
        print("正在通过 SQL 文件重置数据库结构和数据...")
        command = f'mysql -u {config.USERNAME} -p{config.PASSWORD} -h {config.HOSTNAME} {config.DATABASE} < "{SQL_FILE_PATH}"'
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print("数据库重置成功。")
        else:
            print(f"重置数据库时出错：{result.stderr}")
    else:
        print(f"找不到 SQL 文件 '{SQL_FILE_PATH}'，请确保该文件存在于项目根目录中。")


# 执行数据库创建或重置
if __name__ == "__main__":
    create_database_if_not_exists()
