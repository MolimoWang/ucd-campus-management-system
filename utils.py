# utils.py
# 这个类是装饰器，用于限制用户登录后能够访问的页面。
from functools import wraps
from flask import redirect, url_for, session, flash

from models import User


def login_required(role=None):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Please log in to access this page.')
                return redirect(url_for('login'))

            user_id = session['user_id']
            user = User.query.get(user_id)  # 获取当前登录的用户

            if role and user.role != role:  # 检查用户的角色
                flash('You do not have permission to access this page.')
                return redirect(url_for('login'))  # 重定向到login

            return f(*args, **kwargs)
        return decorated_function
    return decorator