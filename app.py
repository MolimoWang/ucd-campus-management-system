import os
import config
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify, g
from functools import wraps
from exts import db
from models import *
from werkzeug.security import generate_password_hash, check_password_hash
from blueprints.forms import RegisterForm, LoginForm
from utils import login_required
from flask_migrate import Migrate

from blueprints.auth import bp as auth_bp
from blueprints.admin import bp as admin_bp
from blueprints.canteen import bp as canteen_bp
from blueprints.librarian import bp as librarian_bp
from blueprints.student import bp as student_bp
from blueprints.teacher import bp as teacher_bp

app = Flask(__name__)

# 绑定配置文件
app.config.from_object(config)

db.init_app(app)

migrate = Migrate(app, db)

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(canteen_bp)
app.register_blueprint(librarian_bp)
app.register_blueprint(student_bp)
app.register_blueprint(teacher_bp)


@app.before_request
def my_before_request():
    user_id = session.get("user_id")
    if user_id:
        user = User.query.get(user_id)
        setattr(g, "user", user)
    else:
        setattr(g, "user", None)

@app.context_processor
def my_context_processor():
    return {"user": g.user}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # 确保创建所有表
    app.run(debug=True)