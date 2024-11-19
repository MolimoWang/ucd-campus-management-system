from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *
from datetime import datetime
bp = Blueprint("canteen", __name__, url_prefix="/canteen_main")

@bp.route('/', endpoint='canteen_main')
def canteen_main():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('canteen_staff_personal_center.html', user=user)


@bp.route('/app')
def canteen_app():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('canteenstaffapp.html', user=user)


# 个人中心
@bp.route('/center')
def canteen_center():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('canteen_staff_personal_center.html', user=user)

# 退出登录路由
@bp.route('/logout')
def logout():
    session.clear()  # 清空用户会话
    flash("You have been logged out.")  # 提示信息
    return redirect(url_for('auth.login'))  # 跳转到登录页面

@bp.route('/library', endpoint='library')
def library():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    return render_template('library.html')

@bp.route('/dining', endpoint='dining')
def dining():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    return render_template('restaurant.html')

@bp.route('/events', endpoint='events')
def events():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    all_events = Event.query.order_by(Event.start_time).all()
    now = datetime.utcnow()  # 获取当前时间（UTC 时间）
    return render_template('event.html', user=user, events=all_events, now=now)
