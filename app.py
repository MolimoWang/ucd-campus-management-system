import os
from flask import Flask, render_template, request, redirect, url_for, flash, session
from extensions import db
from models import User, Student, Teacher, CafeteriaMenu, Event, EventParticipants, Book, BookType, BookToType, BorrowingRecord, ReturningRecord
from werkzeug.security import generate_password_hash, check_password_hash
from forms import RegisterForm, LoginForm
from utils import login_required
from flask_migrate import Migrate  ##数据库迁移用的

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # 用于管理Flask会话
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
migrate = Migrate(app, db)
db.init_app(app)

# 检查配置是否正确
print("当前工作目录:", os.getcwd())
print("数据库路径:", app.config['SQLALCHEMY_DATABASE_URI'])

@app.route('/')
def index():
    return redirect(url_for('login'))


# 注册页面（公开，所有人都可以访问）
@app.route('/register', methods=['GET', 'POST'])
def register():
    # 如果用户已登录，直接跳转到主页或登录后的页面
    if 'user_id' in session:
        flash('You are already logged in.')
        return redirect(url_for('studentmain'))  # 或者重定向到学生主页等

    form = RegisterForm()  # 创建表单实例
    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        password = form.password.data

        # 检查邮箱是否已存在
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already exists. Please choose another one.')
            return redirect(url_for('register'))

        # 创建新用户
        new_user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            role='student'  # 设置用户角色为学生
        )
        db.session.add(new_user)
        db.session.commit()

        # 创建对应的 Student 记录，初始化 `timetable` 和 `dorm` 字段为空字符串
        new_student = Student(id=new_user.id, timetable='', dorm='')
        db.session.add(new_student)
        db.session.commit()

        flash('Registration successful! Please log in.')
        return redirect(url_for('login'))

    return render_template('register.html', form=form)



# 登录页面（公开，所有人都可以访问）
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()  # 假设你已经创建了 LoginForm 表单
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data

        # 查找用户
        user = User.query.filter_by(email=email).first()

        # 验证密码
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id  # 保存登录状态
            session['user_role'] = user.role  # 存储角色
            flash('Login successful!')

            # 根据角色跳转到不同页面
            if user.role == 'student':
                return redirect(url_for('studentmain'))
            elif user.role == 'teacher':
                return redirect(url_for('teachermain'))
            # 如果有其他角色，也可以按需添加
        else:
            flash('Invalid email or password.')

    return render_template('login.html', form=form)


# 注销功能
@app.route('/logout')
def logout():
    session.pop('user_id', None)  # 移除用户会话
    flash('You have been logged out.')
    return redirect(url_for('login'))

# 学生首页
@app.route('/studentmain')
def studentmain():
    # 检查用户是否登录且角色为学生
    if 'user_id' not in session or session.get('user_role') != 'student':
        flash("Access restricted to students only.")
        return redirect(url_for('login'))

    # 获取当前登录用户的学生信息
    user = User.query.get(session['user_id'])
    student = Student.query.filter_by(id=user.id).first()

    return render_template('studentmain.html', user=user, student=student)


# 学生应用页面
@app.route('/studentapp')
@login_required(role='student')
def studentapp():
    return render_template('studentapp.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # 确保创建所有表
    app.run(debug=True)