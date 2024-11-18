from flask import Blueprint, session, flash, redirect, url_for, render_template
from models import *
from datetime import datetime
from decorators import student_check

bp = Blueprint("student", __name__, url_prefix="/student_main")

def get_user_and_student():
    user_id = session.get('user_id')
    if not user_id:  # 没有 user_id，直接返回游客状态
        return None, None

    user_role = session.get('user_role')
    if user_role in ['student', None]:  # 学生或游客允许访问
        user = User.query.get(user_id)  # 查询用户
        student = Student.query.filter_by(id=user.id).first()  # 查询学生
        return user, student

    return None, None  # 非法访问

@bp.route('/')
@student_check
def student_main():
    user, student = get_user_and_student()
    return render_template('studentmain.html', user=user, student=student)

@bp.route('/center')
@student_check
def center():
    user, student = get_user_and_student()
    return render_template('student_personal_center.html', user=user, student=student)


@bp.route('/app')
@student_check
def app():
    user, student = get_user_and_student()
    return render_template('studentapp.html', user=user, student=student)


@bp.route('/library')
@student_check
def library():
    user, _ = get_user_and_student()
    return render_template('library.html', user=user)


@bp.route('/restaurant')
@student_check
def restaurant():
    user, _ = get_user_and_student()
    return render_template('restaurant.html', user=user)


@bp.route('/events')
@student_check
def events():
    user, _ = get_user_and_student()
    all_events = Event.query.order_by(Event.start_time).all()  # 获取所有事件
    now = datetime.utcnow()  # 当前时间
    return render_template('event.html', user=user, events=all_events, now=now)