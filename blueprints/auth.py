"""
Blueprint for authentication and authorization management.
This file:
1. Handles user login and registration.
2. Manages session data for user roles and authentication.
3. Provides routes for guest login and logout.

Modules imported:
- flask: For routing, templates, session management, and request handling.
- werkzeug.security: For secure password hashing and validation.
- blueprints.forms: Custom forms for login and registration.
- models: ORM models for database operations.
"""
from flask import Blueprint, flash, session, redirect, url_for, render_template, request, current_app
from werkzeug.security import check_password_hash, generate_password_hash

from blueprints.forms import LoginForm, RegisterForm
from models import *

# This page is used to manage authorization
bp = Blueprint("auth", __name__, url_prefix="/")

"""
Redirects to the login page as the default route.
Clears any flash messages stored in the session.
"""


@bp.route('/')
def base():
    session.pop('_flashes', None)
    return redirect(url_for('auth.login'))


"""
Login route.
- Handles GET requests to display the login form.
- Handles POST requests to authenticate the user and set session data.
"""


@bp.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate():
        # Log in through email and password
        email = form.email.data
        password = form.password.data

        # Search for Users
        user = User.query.filter_by(email=email).first()

        # Verify password
        if user:
            if check_password_hash(user.password_hash, password):
                session['user_id'] = user.id  # Save login status
                session['user_role'] = user.role  # Storage role
                session['user_name'] = user.username  # Storage username

                flash('Login successful!', 'success')  # Login successful, display success message

                # 增加信息
                current_app.logger.info(f"{user.role} {user.username} logged in.")

                role_redirects = {
                    'student': 'student.student_main',
                    'teacher': 'teacher.teacher_main',
                    'librarian': 'librarian.librarian_main',
                    'canteen': 'canteen.canteen_main',
                    'administrator': 'administrator.administrator_main',

                }
                return redirect(url_for(role_redirects.get(session.get('user_role'), 'auth.login')))
            else:
                flash('Invalid email or password.', 'error')  # Password error, displaying error message
        else:
            flash('User not found.', 'error')  # User does not exist, error message displayed
            return redirect(url_for("auth.login"))

    return render_template('login.html', form=form)


"""
Registration route.
- Handles GET requests to display the registration form.
- Handles POST requests to create a new user in the database.
"""


@bp.route("/register", methods=['GET', 'POST'])
def register():
    form = RegisterForm(request.form)  # Create a form instance

    if request.method == 'GET':
        return render_template("register.html", form=form)
    else:
        if form.validate():
            username = form.username.data
            email = form.email.data
            password = form.password.data
            user_type = form.user_type.data

            # Create a new user
            new_user = User(
                username=username,
                email=email,
                # Encrypt the password to enhance system security and prevent theft
                password_hash=generate_password_hash(password),
                role=user_type  # user type
            )
            try:
                db.session.add(new_user)
                db.session.commit()
                print("New user added to database")
            except Exception as e:
                db.session.rollback()
                print("Error while adding user:", e)

            if user_type == 'student':
                new_student = Student(id=new_user.id, timetable='', dorm='')
                db.session.add(new_student)
                db.session.commit()

            elif user_type == 'teacher':
                new_teacher = Teacher(id=new_user.id, office_location=None, office_hours=None, modules_taught=None,
                                      department=None)
                db.session.add(new_teacher)
                db.session.commit()

            flash('Registration successful! Please log in.')
            return redirect(url_for('auth.login'))

        else:
            # If the form validation fails, an error message will be displayed
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f"{field.capitalize()}: {error}", 'error')

            print(form.errors)
            return render_template('register.html', form=form)


"""
Guest login route.
- Sets session data for a guest user.
- Redirects to the student main page.
"""


@bp.route("/guest_login")
def guest_login():
    # Set tourist identity
    session['user_id'] = None  # Do not set user ID
    session['user_role'] = None  # Tourist role
    flash('You are now logged in as a Guest.')
    return redirect(url_for('student.student_main'))  # Reuse student homepage


"""
Logout route.
- Clears the session data for the user.
- Redirects to the login page.
"""


@bp.route("/logout")
def logout():
    session.pop('user_id', None)  # Remove user session
    session.pop('user_role', None)  # Remove user role
    flash('You have been logged out.')
    return redirect(url_for('auth.login'))
