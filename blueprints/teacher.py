from flask import Blueprint, session, flash, redirect, url_for, render_template, request
from flask import Blueprint, session, flash, redirect, url_for, render_template
from datetime import datetime
from models import *
from decorators import teacher_check

bp = Blueprint("teacher", __name__, url_prefix="/teacher_main")

# 教师主页
@bp.route('/', endpoint='teacher_main')
@teacher_check
def teacher_main():
    # if 'user_id' not in session or session.get('user_role') != 'teacher':
    #     flash("Access restricted to teachers only.")
    #     return redirect(url_for(f"{session['user_role']}.{session['user_role']}_main") if session.get('user_role') else url_for('auth.login'))
    user = User.query.get(session['user_id'])
    return render_template('teachermain.html', user=user)

# 教师应用页面
@bp.route('/app', endpoint='teacher_app')
@teacher_check
def teacher_app():
    user = User.query.get(session['user_id'])
    return render_template('teacherapp.html', user=user)

# 教师个人中心
@bp.route('/center', endpoint='teacher_center')
@teacher_check
def teacher_center():
    user = User.query.get(session['user_id'])
    return render_template('teacher_personal_center.html', user=user)

@bp.route('/library')
@teacher_check
def library():
    user = User.query.get(session['user_id'])
    return render_template('library.html', user=user)

@bp.route('/dining')
@teacher_check
def dining():
    user = User.query.get(session['user_id'])
    return render_template('restaurant.html', user=user)

@bp.route('/events')
@teacher_check
def events():
    all_events = Event.query.order_by(Event.start_time).all()  # 查询所有事件
    now = datetime.utcnow()  # 获取当前时间
    return render_template('event.html', user=User.query.get(session['user_id']), events=all_events, now=now)

@bp.route('/add_event', methods=['GET', 'POST'])
@teacher_check
def add_event():
    if request.method == 'POST':  # 确保这里使用 Flask 的 request
        title = request.form['title']
        location = request.form['location']
        start_time = request.form['start_time']
        end_time = request.form['end_time']
        description = request.form['description']

        # 保存到数据库
        new_event = Event(
            title=title,
            location=location,
            start_time=start_time,
            end_time=end_time,
            description=description,
            created_by=session['user_id']
        )
        db.session.add(new_event)
        db.session.commit()
        flash("Event added successfully!")
        return redirect(url_for('teacher.events'))

    return render_template('add_event.html', user=User.query.get(session['user_id']))

