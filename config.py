HOSTNAME = '127.0.0.1'
PORT = '3306'
DATABASE = ''
USERNAME = 'root'
PASSWORD = ''
DB_URI = f'mysql+pymysql://{USERNAME}:{PASSWORD}@{HOSTNAME}:{PORT}/{DATABASE}?charset=utf8mb4'
SQLALCHEMY_DATABASE_URI = DB_URI
SQLALCHEMY_TRACK_MODIFICATIONS = False


SECRET_KEY = "abcdefghigklmnopqrstuvwxyz"
'''
Everyone just needs to change their Password and their table name when they log in, 
which is password and Database, 
and I use the table name stage3 now if it's local storage, 
my recommendation is to have a text record every time you add it, 
so you know what's going on with the database For example, 
if I add the User, should I have a txt file to let the other two people know what I added, 
mainly because the database is on my own and no one else can access it
'''