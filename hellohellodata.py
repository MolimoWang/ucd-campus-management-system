import os
from app import app

# 获取数据库路径
db_uri = app.config['SQLALCHEMY_DATABASE_URI']
db_path = db_uri.replace("sqlite:///", "")

# 输出数据库路径
print("数据库路径:", db_path)

# 检查数据库文件是否存在
if os.path.exists(db_path):
    print("数据库文件存在于:", db_path)
else:
    print("未找到数据库文件。请检查路径是否正确。")
