"""
Blueprint for canteen staff module in the Flask application.
This file:
1. Handles routes specific to canteen staff operations.
2. Restricts access to users with the "canteen" role.
3. Provides functionalities such as personal center, app access, event viewing, and dining information.

Modules imported:
- flask: For routing, session management, and rendering templates.
- models: ORM models for interacting with the database.
- datetime: For handling current date and time in the application.
"""
from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *
from datetime import datetime

# Define the blueprint for canteen staff
bp = Blueprint("canteen", __name__, url_prefix="/canteen_main")

"""
Main page for canteen staff.
- Verifies user is logged in and has the 'canteen' role.
- Displays the personal center page for canteen staff.
"""


@bp.route('/', endpoint='canteen_main')
def canteen_main():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('canteen_staff_personal_center.html', user=user)


"""
Canteen staff app page.
- Restricted to canteen staff.
- Displays the canteen staff app dashboard.
"""


@bp.route('/app')
def canteen_app():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('canteenstaffapp.html', user=user)


"""
Personal center page for canteen staff.
- Restricted to users with the "canteen" role.
- Displays personal information and actions specific to canteen staff.
"""


@bp.route('/center')
def canteen_center():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('canteen_staff_personal_center.html', user=user)


"""
Logout route for canteen staff.
- Clears the session and redirects to the login page.
"""


@bp.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for('auth.login'))


"""
Library page for canteen staff.
- Restricted to users with the "canteen" role.
- Displays the library information.
"""


@bp.route('/library', endpoint='library')
def library():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    return render_template('library.html')


"""
Dining information page for canteen staff.
- Restricted to users with the "canteen" role.
- Displays dining-related information.
"""


@bp.route('/dining', endpoint='dining')
def dining():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    return render_template('restaurant.html')


"""
Event page for canteen staff.
- Restricted to users with the "canteen" role.
- Displays a list of events sorted by start time and highlights current events.
"""


@bp.route('/events', endpoint='events')
def events():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    all_events = Event.query.order_by(Event.start_time).all()
    now = datetime.utcnow()
    return render_template('event.html', user=user, events=all_events, now=now)


@bp.route('/exampaper_detail/<int:paper_id>')
def exampaper_detail(paper_id):
    paper = Exampaper.query.get_or_404(paper_id)

    pdf_path = paper.pdf_path.replace("\\", "/")
    return render_template('exampaper_detail.html', paper=paper, pdf_path=pdf_path)
