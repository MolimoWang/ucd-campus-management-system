from functools import wraps
from flask import g, redirect, url_for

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
