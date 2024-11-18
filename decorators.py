from functools import wraps
from flask import g, redirect, url_for, session, flash


def login_required(func):
    # 装饰器
    @wraps(func)
    def inner(*args, **kwargs):
        if g.user:
            # 用户登录
            return func(*args, **kwargs)
        else:
            # 非用户登录
            return redirect(url_for("auth.login"))
    return inner

def canteen_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'canteen':
            flash("Access restricted to canteen staff only.")
            return redirect(url_for(f"{session.get('user_role')}.{session.get('user_role')}_main") if session.get('user_role') else url_for('auth.login'))
        return func(*args, **kwargs)

    return decorated_function

def teacher_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'teacher':
            flash("Access restricted to teachers only.")
            return redirect(url_for(f"{session.get('user_role')}.{session.get('user_role')}_main") if session.get('user_role') else url_for('auth.login'))
        return func(*args, **kwargs)
    return decorated_function

def student_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') not in ['student', None]:
            flash("Access restricted to students and guests only.")
            print(session.get('user_role'))
            return redirect(url_for(f"{session.get('user_role')}.{session.get('user_role')}_main") if session.get('user_role') else url_for('auth.login'))
        return func(*args, **kwargs)
    return decorated_function

def librarian_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'librarian':
            flash("Access restricted to librarians only.")
            return redirect(url_for(f"{session.get('user_role')}.{session.get('user_role')}_main") if session.get('user_role') else url_for('auth.login'))
        return func(*args, **kwargs)
    return decorated_function

def admin_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'administrator':
            flash("Access restricted to administrators only.")
            return redirect(url_for(f"{session.get('user_role')}.{session.get('user_role')}_main") if session.get('user_role') else url_for('auth.login'))
        return func(*args, **kwargs)
    return decorated_function