from flask import Blueprint, session, flash, redirect, url_for, render_template, request


from flask import Blueprint, session, flash, redirect, url_for, render_template
from datetime import datetime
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
    if 'user_id' not in session or session.get('user_role') not in ['teacher', 'student']:
        flash("Access restricted.")
        return redirect(url_for('auth.login'))

    all_events = Event.query.order_by(Event.start_time).all()  # 查询所有事件
    now = datetime.utcnow()  # 获取当前时间
    return render_template('event.html', user=User.query.get(session['user_id']), events=all_events, now=now)



@bp.route('/add_event', methods=['GET', 'POST'])
def add_event():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to teachers only.")
        return redirect(url_for('auth.login'))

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

