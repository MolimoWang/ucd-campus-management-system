from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *
from datetime import datetime
bp = Blueprint("student", __name__, url_prefix="/student_main")

@bp.route('/')
def student_main():
    # 检查用户是否登录且角色为学生
    if 'user_id' not in session or session.get('user_role') != 'student':
        flash("Access restricted to students only.")
        return redirect(url_for('auth.login'))

    # 获取当前登录用户的学生信息
    user = User.query.get(session['user_id'])
    student = Student.query.filter_by(id=user.id).first()

    return render_template('studentmain.html', user=user, student=student)

@bp.route('/center')
def center():
    if 'user_id' not in session or session.get('user_role') != 'student':
        flash("Access restricted to students only.")
        return redirect(url_for('auth.login'))

    # 获取当前登录用户的学生信息
    user = User.query.get(session['user_id'])
    student = Student.query.filter_by(id=user.id).first()

    return render_template('student_personal_center.html', user=user, student=student)

@bp.route('/app')
def app():
    if 'user_id' not in session or session.get('user_role') != 'student':
        flash("Access restricted to students only.")
        return redirect(url_for('auth.login'))

    # 获取当前登录用户的学生信息
    user = User.query.get(session['user_id'])
    student = Student.query.filter_by(id=user.id).first()

    return render_template('studentapp.html', user=user, student=student)

@bp.route('/library')
def library():
    if 'user_id' not in session or session.get('user_role') != 'student':
        flash("Access restricted to students only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('library.html', user=user)

@bp.route('/restaurant')
def restaurant():
    if 'user_id' not in session or session.get('user_role') != 'student':
        flash("Access restricted to students only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('restaurant.html', user=user)

@bp.route('/events')
def events():
    if 'user_id' not in session or session.get('user_role') != 'student':
        flash("Access restricted to students only.")
        return redirect(url_for('auth.login'))

    all_events = Event.query.order_by(Event.start_time).all()  # 获取所有事件
    now = datetime.utcnow()  # 当前时间
    return render_template('event.html', user=User.query.get(session['user_id']), events=all_events, now=now)