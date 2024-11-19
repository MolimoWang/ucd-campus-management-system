"""
Blueprint for librarian module in the Flask application.
This file:
1. Provides routes for librarian-specific operations.
2. Restricts access to users with the "librarian" role.
3. Includes functionalities such as personal center, app access, library management, event viewing, and email redirection.

Modules imported:
- flask: For routing, session management, and rendering templates.
- models: ORM models for interacting with the database.
- datetime: For handling current date and time in the application.
"""
from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *
from datetime import datetime

bp = Blueprint("librarian", __name__, url_prefix="/librarian_main")

"""
Main page for librarians.
- Verifies the user is logged in and has the 'librarian' role.
- Displays the main dashboard for librarians.
"""


@bp.route('/', endpoint='librarian_main')
def librarian_main():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('librarianmain.html', user=user)


"""
Librarian app dashboard.
- Restricted to users with the 'librarian' role.
- Displays the app dashboard specific to librarians.
"""


@bp.route('/app', endpoint='librarian_app')
def librarian_app():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('librarianapp.html', user=user)


"""
Personal center page for librarians.
- Restricted to users with the 'librarian' role.
- Displays personal details and role-specific actions.
"""


@bp.route('/center', endpoint='librarian_center')
def librarian_center():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('librarian_personal_center.html', user=user)


"""
Library management page.
- Restricted to users with the 'librarian' role.
- Displays the library management interface.
"""


@bp.route('/library')
def library():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('library.html', user=user)


"""
Email redirection page for librarians.
- Redirects to Gmail for email management.
"""


@bp.route('/email')
def email():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return redirect("https://mail.google.com/", code=302)


"""
Restaurant page for librarians.
- Restricted to users with the 'librarian' role.
- Displays the restaurant management interface.
"""


@bp.route('/restaurant')
def restaurant():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('restaurant.html', user=user)


"""
Event management page for librarians.
- Restricted to users with the 'librarian' role.
- Displays all events sorted by start time and highlights the current time.
"""


@bp.route('/events')
def events():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    all_events = Event.query.order_by(Event.start_time).all()
    now = datetime.utcnow()
    return render_template('event.html', user=user, events=all_events, now=now)
