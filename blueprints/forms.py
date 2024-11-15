# forms.py表单
import wtforms
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, Length
from models import *


class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=4, max=150, message="用户名格式错误")])
    email = StringField('Email', validators=[DataRequired(), Email(message="邮箱格式错误")])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6, message="密码格式错误")])
    user_type = SelectField('User Type', choices=[
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('administrator', 'Administrator'),
        ('librarian', 'Librarian'),
        ('canteen', 'Canteen Staff')
    ], validators=[DataRequired()])

    # 检查邮箱是否存在
    def validate_email(self, field):
        email = field.data
        user = User.query.filter_by(email=email).first()
        if user:
            raise wtforms.ValidationError(message="该邮箱已经被注册")

    submit = SubmitField('Register')


class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')
