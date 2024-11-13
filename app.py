import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from functools import wraps
import config
from exts import db
from models import *
from werkzeug.security import generate_password_hash, check_password_hash
from forms import RegisterForm, LoginForm
from utils import login_required
from flask_migrate import Migrate

app = Flask(__name__)

app.secret_key = 'your_secret_key'
app.config.from_object(config)

db.init_app(app)

migrate = Migrate(app, db)


@app.route('/')
def index():
    return redirect(url_for('login'))


# 注册页面（公开，所有人都可以访问）
@app.route('/register', methods=['GET', 'POST'])
def register():
    # 如果用户已登录，直接跳转到主页或登录后的页面
    if 'user_id' in session:
        flash('You are already logged in.')
        # 根据用户角色跳转到不同的主页
        if session.get('user_role') == 'student':
            return redirect(url_for('studentmain'))
        elif session.get('user_role') == 'teacher':
            return redirect(url_for('teachermain'))
        elif session.get('user_role') == 'librarian':
            return redirect(url_for('librarianmain'))
        elif session.get('user_role') == 'canteen':
            return redirect(url_for('canteenmain'))
        elif session.get('user_role') == 'administrator':
            return redirect(url_for('adminmain'))

    form = RegisterForm()  # 创建表单实例
    if form.validate_on_submit():
        print("Form data is valid")
        username = form.username.data
        email = form.email.data
        password = form.password.data
        user_type = form.user_type.data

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
            role=user_type  # 使用选择的用户类型作为角色
        )
        try:
            db.session.add(new_user)
            db.session.commit()
            print("New user added to database")
        except Exception as e:
            db.session.rollback()
            print("Error while adding user:", e)

        if user_type == 'student':
            new_student = Student(id=new_user.id, timetable='', dorm='')
            db.session.add(new_student)
            db.session.commit()

        elif user_type == 'teacher':
            new_teacher = Teacher(id=new_user.id, office_location=None, office_hours=None, modules_taught=None, department=None )
            db.session.add(new_teacher)
            db.session.commit()


        flash('Registration successful! Please log in.')
        return redirect(url_for('login'))

        # 如果表单验证失败，显示错误信息
    if form.errors:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{field.capitalize()}: {error}", 'error')

    print(form.errors)
    return render_template('register.html', form=form)


# 登录页面（公开，所有人都可以访问）
@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        flash('You are already logged in.')
        # 根据用户角色跳转到对应的主页
        if session.get('user_role') == 'student':
            return redirect(url_for('studentmain'))
        elif session.get('user_role') == 'teacher':
            return redirect(url_for('teachermain'))
        elif session.get('user_role') == 'librarian':
            return redirect(url_for('librarianmain'))
        elif session.get('user_role') == 'canteen':
            return redirect(url_for('canteenmain'))
        elif session.get('user_role') == 'administrator':
            return redirect(url_for('adminmain'))
    form = LoginForm()  # 假设你已经创建了 LoginForm 表单
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data

        # 查找用户
        user = User.query.filter_by(email=email).first()

        # 验证密码
        if user:
            if check_password_hash(user.password_hash, password):
                session['user_id'] = user.id  # 保存登录状态
                session['user_role'] = user.role  # 存储角色
                flash('Login successful!', 'success')  # 登录成功，显示成功消息

                # 根据角色跳转到不同页面
                if user.role == 'student':
                    return redirect(url_for('studentmain'))
                elif user.role == 'teacher':
                    return redirect(url_for('teachermain'))
                elif user.role == 'librarian':
                    return redirect(url_for('librarianmain'))
                elif user.role == 'canteen':
                    return redirect(url_for('canteenmain'))
                elif user.role == 'administrator':
                    return redirect(url_for('adminmain'))
            else:
                flash('Invalid email or password.', 'error')  # 密码错误，显示错误消息
        else:
            flash('User not found.', 'error')  # 用户不存在，显示错误消息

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


# 图书管理员首页
@app.route('/librarianmain')
def librarianmain():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    return render_template('librarianmain.html', user=user)


# 图书管理员首页
@app.route('/teachermain')
def teachermain():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to librarians only.")
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    return render_template('teachermain.html', user=user)


# 食堂工作人员首页
@app.route('/canteenmain')
def canteenmain():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    return render_template('canteen_staff_personal_center.html', user=user)


# 管理员首页
@app.route('/adminmain')
def adminmain():
    if 'user_id' not in session or session.get('user_role') != 'administrator':
        flash("Access restricted to administrators only.")
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    return render_template('account_manage_admin.html', user=user)


@app.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)

    # 检查当前删除的是否是管理员本人
    if user.id == session.get('user_id') and session.get('user_role') == 'administrator':
        # 注销管理员的会话，让管理员飞起来
        session.pop('user_id', None)
        session.pop('user_role', None)
        flash('Your account has been deleted. Please log in again.', 'warning')

        # 返回给前端一个重定向提示
        return jsonify({'redirect': '/login'}), 204  # 成功删除，返回重定向信息

    try:
        # 删除用户
        db.session.delete(user)
        db.session.commit()
        return '', 204  # 成功删除用户，返回空响应
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# 获取学生用户
@app.route('/api/users/students', methods=['GET'])
def get_students():
    try:
        users = db.session.query(User, Student).join(Student, User.id == Student.id).filter(User.role == 'student').all()

        if not users:
            return jsonify({'error': 'No students found'}), 404

        result = []
        for user, extra in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
                'department': getattr(extra, 'department', None),  # 获取department字段
                'timetable': getattr(extra, 'timetable', None),  # 学生特有字段
                'dorm': getattr(extra, 'dorm', None),  # 学生特有字段
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# 获取教师用户
@app.route('/api/users/teachers', methods=['GET'])
def get_teachers():
    try:
        users = db.session.query(User, Teacher).join(Teacher, User.id == Teacher.id).filter(User.role == 'teacher').all()

        if not users:
            return jsonify({'error': 'No teachers found'}), 404

        result = []
        for user, extra in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
                'department': getattr(extra, 'department', None),  # 获取department字段
                'office_location': getattr(extra, 'office_location', None),  # 教师特有字段
                'office_hours': getattr(extra, 'office_hours', None),  # 教师特有字段
                'modules_taught': getattr(extra, 'modules_taught', None),  # 教师特有字段
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# 获取管理员用户
@app.route('/api/users/administrators', methods=['GET'])
def get_administrators():
    try:
        users = db.session.query(User).filter(User.role == 'administrator').all()

        if not users:
            return jsonify({'error': 'No administrators found'}), 404

        result = []
        for user in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# 获取图书馆管理员用户
@app.route('/api/users/librarians', methods=['GET'])
def get_librarians():
    try:
        users = db.session.query(User).filter(User.role == 'librarian').all()

        if not users:
            return jsonify({'error': 'No librarians found'}), 404

        result = []
        for user in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# 获取食堂管理员用户
@app.route('/api/users/canteens', methods=['GET'])
def get_canteens():
    try:
        users = db.session.query(User).filter(User.role == 'canteen').all()

        if not users:
            return jsonify({'error': 'No canteen users found'}), 404

        result = []
        for user in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500



# 学生应用页面
@app.route('/studentapp')
@login_required(role='student')
def studentapp():
    return render_template('studentapp.html')


def login_required(role=None):
    def wrapper(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Please log in to access this page.')
                return redirect(url_for('login'))
            if role and session.get('user_role') != role:
                flash('Access restricted to {} only.'.format(role))
                return redirect(url_for('login'))
            return f(*args, **kwargs)
        return decorated_function
    return wrapper

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # 确保创建所有表
    app.run(debug=True)
