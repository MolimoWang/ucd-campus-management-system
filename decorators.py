"""
Custom decorators for role-based access control and login verification.
This file:
1. Provides a generic `login_required` decorator to ensure users are logged in.
2. Defines role-specific decorators (`canteen_check`, `teacher_check`, `student_check`, etc.)
   to restrict access to particular user roles.
3. Uses Flask's `session` and `g` objects to manage user authentication and roles.

Modules imported:
- functools.wraps: Used to preserve the metadata of the original function when applying a decorator.
- flask: Provides `g`, `redirect`, `url_for`, `session`, and `flash` for session management, routing, and user feedback.
"""
from functools import wraps
from flask import g, redirect, url_for, session, flash, current_app

"""
Decorator to ensure the user is logged in.
- Redirects unauthenticated users to the login page.
"""


def login_required(func):
    @wraps(func)
    def inner(*args, **kwargs):
        if g.user:
            return func(*args, **kwargs)
        else:
            return redirect(url_for("auth.login"))

    return inner


"""
Decorator to restrict access to canteen staff.
- Redirects users who are not canteen staff to their respective main pages or the login page.
"""


def canteen_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'canteen':
            flash("Access restricted to canteen staff only.")

            user_role = session.get('user_role')
            user_name = session.get('user_name')

            if user_role:
                current_app.logger.warning(f"{user_role} {user_name} wants to access canteen page but be rejected.")
                return redirect(url_for(f"{user_role}.{user_role}_main"))
            else:
                current_app.logger.warning("Guest wants to access canteen page but be rejected.")
                return redirect(url_for('auth.login'))

        return func(*args, **kwargs)

    return decorated_function


"""
Decorator to restrict access to teachers.
- Redirects users who are not teachers to their respective main pages or the login page.
"""


def teacher_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'teacher':
            flash("Access restricted to teachers only.")

            user_role = session.get('user_role')
            user_name = session.get('user_name')

            if user_role:
                current_app.logger.warning(f"{user_role} {user_name} wants to access teacher page but be rejected.")
                return redirect(url_for(f"{user_role}.{user_role}_main"))
            else:
                current_app.logger.warning("Guest wants to access teacher page but be rejected.")
                return redirect(url_for('auth.login'))

        return func(*args, **kwargs)

    return decorated_function


"""
Decorator to restrict access to students (and optionally guests).
- Redirects users who are not students or guests to their respective main pages or the login page.
"""


def student_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') not in ['student', None]:
            flash("Access restricted to students and guests only.")

            user_role = session.get('user_role')
            user_name = session.get('user_name')

            if user_role:
                current_app.logger.warning(f"{user_role} {user_name} wants to access student page but be rejected.")
                return redirect(url_for(f"{user_role}.{user_role}_main"))
            else:
                return redirect(url_for('auth.login'))
        return func(*args, **kwargs)

    return decorated_function


"""
Decorator to restrict access to librarians.
- Redirects users who are not librarians to their respective main pages or the login page.
"""


def librarian_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'librarian':
            flash("Access restricted to librarians only.")

            user_role = session.get('user_role')
            user_name = session.get('user_name')

            if user_role:
                current_app.logger.warning(f"{user_role} {user_name} wants to access librarian page but be rejected.")
                return redirect(url_for(f"{user_role}.{user_role}_main"))
            else:
                current_app.logger.warning("Guest wants to access librarian page but be rejected.")
                return redirect(url_for('auth.login'))

        return func(*args, **kwargs)

    return decorated_function


"""
Decorator to restrict access to administrators.
- Redirects users who are not administrators to their respective main pages or the login page.
"""


def admin_check(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'administrator':
            flash("Access restricted to administrators only.")

            user_role = session.get('user_role')
            user_name = session.get('user_name')

            if user_role:
                current_app.logger.warning(f"{user_role} {user_name} wants to access administrator page but be rejected.")
                return redirect(url_for(f"{user_role}.{user_role}_main"))
            else:
                current_app.logger.warning("Guest wants to access administrator page but be rejected.")
                return redirect(url_for('auth.login'))

        return func(*args, **kwargs)

    return decorated_function