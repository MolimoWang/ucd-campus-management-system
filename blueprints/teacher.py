from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *

bp = Blueprint("teacher", __name__, url_prefix="/teacher_main")

# 教师主页
@bp.route('/', endpoint='teacher_main')
def teacher_main():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to teachers only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('teachermain.html', user=user)

# 教师应用页面
@bp.route('/app', endpoint='teacher_app')
def teacher_app():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to teachers only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('teacherapp.html', user=user)

# 教师个人中心
@bp.route('/center', endpoint='teacher_center')
def teacher_center():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to teachers only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('teacher_personal_center.html', user=user)

@bp.route('/library')
def library():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to teachers only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('library.html', user=user)

@bp.route('/dining')
def dining():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to teachers only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('restaurant.html', user=user)



@bp.route('/events')
def events():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to teachers only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('event.html', user=user)
