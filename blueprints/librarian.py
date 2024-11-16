from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *

bp = Blueprint("librarian", __name__, url_prefix="/librarian_main")

# 图书管理员主页
@bp.route('/', endpoint='librarian_main')
def librarian_main():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('librarianmain.html', user=user)

# 图书管理员应用页面
@bp.route('/app', endpoint='librarian_app')
def librarian_app():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('librarianapp.html', user=user)

# 图书管理员个人中心
@bp.route('/center', endpoint='librarian_center')
def librarian_center():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('librarian_personal_center.html', user=user)