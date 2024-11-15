from flask import Blueprint, flash, session, redirect, url_for, render_template, request
from werkzeug.security import check_password_hash, generate_password_hash

from blueprints.forms import LoginForm, RegisterForm
from models import *

# 这个页面用来管理授权
bp = Blueprint("auth", __name__, url_prefix="/")

@bp.route('/')
def base():
    return redirect(url_for('auth.login'))

# GET: 从服务器上获取数据
# POST: 向服务器提交数据

@bp.route("/login", methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        flash('You are already logged in.')

        # 根据用户角色跳转到对应的主页
        role_redirects = {
            'student': 'student.student_main',
            'teacher': 'teacher.teacher_main',
            'librarian': 'librarian.librarian_main',
            'canteen': 'canteen.canteen_main',
            'administrator': 'admin.admin_main'
        }
        return redirect(url_for(role_redirects.get(session.get('user_role'))))

    form = LoginForm()

    if form.validate():
        # 通过邮箱和密码登录
        email = form.email.data
        password = form.password.data

        # 查找用户
        user = User.query.filter_by(email=email).first()

        # 验证密码
        if user:
            if check_password_hash(user.password_hash, password):
                session['user_id'] = user.id  # 保存登录状态
                session['user_role'] = user.role  # 存储角色
                session['eamil'] = user.email
                flash('Login successful!', 'success')  # 登录成功，显示成功消息

                # 根据角色跳转到不同页面
                if user.role == 'student':
                    return redirect(url_for('student.student_main'))
                elif user.role == 'teacher':
                    return redirect(url_for('teacher.teacher_main'))
                elif user.role == 'librarian':
                    return redirect(url_for('librarian.librarian_main'))
                elif user.role == 'canteen':
                    return redirect(url_for('canteen.canteen_main'))
                elif user.role == 'administrator':
                    return redirect(url_for('admin.admin_main'))
            else:
                flash('Invalid email or password.', 'error')  # 密码错误，显示错误消息
        else:
            flash('User not found.', 'error')  # 用户不存在，显示错误消息
            return redirect(url_for("auth.login"))

    return render_template('login.html', form=form)


@bp.route("/register", methods=['GET', 'POST'])
def register():
    form = RegisterForm(request.form)  # 创建表单实例

    if request.method == 'GET':
        return render_template("register.html", form=form)
    else:
        # 如果用户已登录，直接跳转到主页或登录后的页面
        # if 'user_id' in session:
        #     flash('You are already logged in.')
        #     # 根据用户角色跳转到不同的主页
        #     if session.get('user_role') == 'student':
        #         return redirect(url_for('student_main'))
        #     elif session.get('user_role') == 'teacher':
        #         return redirect(url_for('teacher_main'))
        #     elif session.get('user_role') == 'librarian':
        #         return redirect(url_for('librarian_main'))
        #     elif session.get('user_role') == 'canteen':
        #         return redirect(url_for('canteen_main'))
        #     elif session.get('user_role') == 'administrator':
        #         return redirect(url_for('admin_main'))

        if form.validate():
            username = form.username.data
            email = form.email.data
            password = form.password.data
            user_type = form.user_type.data

            # 创建新用户
            new_user = User(
                username=username,
                email=email,
                # 加密后的密码,提高系统的安全性,防止被盗用
                password_hash=generate_password_hash(password),
                role=user_type  # 用户类型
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
                new_teacher = Teacher(id=new_user.id, office_location=None, office_hours=None, modules_taught=None,
                                      department=None)
                db.session.add(new_teacher)
                db.session.commit()

            flash('Registration successful! Please log in.')
            return redirect(url_for('auth.login'))

        else:
            # 如果表单验证失败，显示错误信息
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f"{field.capitalize()}: {error}", 'error')

            print(form.errors)
            return render_template('register.html', form=form)

@bp.route("/logout")
def logout():
    session.pop('user_id', None)  # 移除用户会话
    session.pop('user_role', None)  # 移除用户角色
    flash('You have been logged out.')
    return redirect(url_for('auth.login'))
