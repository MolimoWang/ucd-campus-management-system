"""
Forms for user authentication and registration.
This file:
1. Defines WTForms-based forms for user registration and login.
2. Includes field-level validation for data integrity and format checks.
3. Provides user-friendly error messages for validation failures.

Modules imported:
- wtforms: Core library for defining form fields and validations.
- flask_wtf: Flask extension for working with forms and CSRF protection.
- models: ORM models for querying the database.
"""
import wtforms
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, Length
from models import *

"""
Form for user registration.
- Fields:
  1. Username: Required, must be 4-150 characters.
  2. Email: Required, must be in email format.
  3. Password: Required, must be at least 6 characters.
  4. User Type: Dropdown to select user roles.
- Validation:
  1. Unique email check against the database.
"""


class RegisterForm(FlaskForm):
    username = StringField('Username',
                           validators=[DataRequired(), Length(min=4, max=150, message="Invalid username format.")])
    email = StringField('Email', validators=[DataRequired(), Email(message="Invalid email format.")])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6, message="Invalid password format.")])
    user_type = SelectField('User Type', choices=[
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('administrator', 'Administrator'),
        ('librarian', 'Librarian'),
        ('canteen', 'Canteen Staff')
    ], validators=[DataRequired()])

    """
      Custom validator for email field.
      - Checks if the email already exists in the database.
      - Raises a validation error if the email is already registered.
      """

    def validate_email(self, field):
        email = field.data
        user = User.query.filter_by(email=email).first()
        if user:
            raise wtforms.ValidationError(message="This email has already been registered")

    submit = SubmitField('Register')


"""
Form for user login.
- Fields:
  1. Email: Required, must be in email format.
  2. Password: Required.
- No custom validations in this form.
"""


class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')
