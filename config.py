HOSTNAME = '127.0.0.1'
PORT = '3306'
DATABASE = 'stage3'
USERNAME = 'root'
PASSWORD = 'qsc135790'
DB_URI = f'mysql+pymysql://{USERNAME}:{PASSWORD}@{HOSTNAME}:{PORT}/{DATABASE}?charset=utf8mb4'
SQLALCHEMY_DATABASE_URI = DB_URI
SQLALCHEMY_TRACK_MODIFICATIONS = False


SECRET_KEY = "abcdefghigklmnopqrstuvwxyz"
'''
每个人登录的时候只需要更改一下自己的密码和表名,也就是Password和Database,我自己用的表名是stage3
现在如果是本地存储,我的建议是每次增加的时候,都有一个文本记录,这样知道都对数据库进行了哪些操作
比如我在添加了用户User,我应该有个txt文件来让剩下两个人知道我加了什么,主要还是因为数据库在个人本地,其他人无法访问到
'''