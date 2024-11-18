from flask import Blueprint, session, flash, redirect, url_for, render_template
from models import *
from datetime import datetime
from decorators import librarian_check

bp = Blueprint("librarian", __name__, url_prefix="/librarian_main")

# 图书管理员主页
@bp.route('/', endpoint='librarian_main')
@librarian_check
def librarian_main():
    # if 'user_id' not in session or session.get('user_role') != 'librarian':
    #     flash("Access restricted to librarians only.")
    #     return redirect(url_for('auth.login'))
    user = User.query.get(session['user_id'])
    return render_template('librarianmain.html', user=user)

# 图书管理员应用页面
@bp.route('/app', endpoint='librarian_app')
@librarian_check
def librarian_app():
    user = User.query.get(session['user_id'])
    return render_template('librarianapp.html', user=user)

# 图书管理员个人中心
@bp.route('/center', endpoint='librarian_center')
@librarian_check
def librarian_center():
    user = User.query.get(session['user_id'])
    return render_template('librarian_personal_center.html', user=user)

@bp.route('/library')
@librarian_check
def library():
    user = User.query.get(session['user_id'])
    return render_template('library.html', user=user)

@bp.route('/email')
@librarian_check
def email():
    user = User.query.get(session['user_id'])
    return redirect("https://mail.google.com/", code=302)

@bp.route('/restaurant')
@librarian_check
def restaurant():
    user = User.query.get(session['user_id'])
    return render_template('restaurant.html', user=user)

@bp.route('/events')
@librarian_check
def events():
    user = User.query.get(session['user_id'])
    all_events = Event.query.order_by(Event.start_time).all()
    now = datetime.utcnow()  # 获取当前时间（UTC 时间）
    return render_template('event.html', user=user, events=all_events, now=now)
