from datetime import datetime

from flask import Flask, render_template
# from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  # 数据库路径
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False, unique=True)
    email = db.Column(db.String(150), nullable=False, unique=True)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Student(db.Model):
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)
    timetable = db.Column(db.String(200))
    dorm = db.Column(db.String(100))

class Teacher(db.Model):
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)
    office_location = db.Column(db.String(100))
    office_hours = db.Column(db.String(100))
    modules_taught = db.Column(db.String(200))

class Staff(db.Model):
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)
    department = db.Column(db.String(100))
    role_description = db.Column(db.String(200))

class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    items = db.Column(db.Text, nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)

    staff = db.relationship('Staff', backref='menus')

@app.route('/')
def login():
    return render_template('login.html')

if __name__ == '__main__':
    db.create_all()  # 创建数据库表
    app.run(debug=True)
