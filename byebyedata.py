import os
from app import db, app

# 还在为数据库迁移而烦恼吗？来试试这个一键清除数据库的米奇妙妙小工具吧--圣诞老人 留

db_path = os.path.join(os.path.dirname(__file__), 'users.db')
print("数据库文件路径:", db_path)

if os.path.exists(db_path):
    os.remove(db_path)
    print("数据库文件已删除。")
else:
    print("未找到数据库文件，将创建新文件。")

with app.app_context():
    db.create_all()
    print("数据库表已创建。")
