"""
Blueprint for teacher module in the Flask application.
This file:
1. Provides routes specific to teacher-related operations.
2. Restricts access to users with the "teacher" role using the `teacher_check` decorator.
3. Includes functionalities such as personal center, app access, library, dining, event management, and event creation.

Modules imported:
- flask: For routing, session management, rendering templates, and handling requests.
- datetime: For handling current date and time in the application.
- models: ORM models for interacting with the database.
- decorators: Custom decorators for role-based access control.
"""
from flask import Blueprint, session, flash, redirect, url_for, render_template, request
from models import *
from decorators import teacher_check

bp = Blueprint("teacher", __name__, url_prefix="/teacher_main")

"""
Main page for teachers.
- Restricted to users with the "teacher" role.
- Displays the main dashboard for teachers.
"""


@bp.route('/', endpoint='teacher_main')
@teacher_check
def teacher_main():
    # if 'user_id' not in session or session.get('user_role') != 'teacher':
    #     flash("Access restricted to teachers only.")
    #     return redirect(url_for(f"{session['user_role']}.{session['user_role']}_main") if session.get('user_role') else url_for('auth.login'))
    user = User.query.get(session['user_id'])
    return render_template('teachermain.html', user=user)


"""
Teacher app dashboard.
- Restricted to users with the "teacher" role.
- Displays the app dashboard specific to teachers.
"""


@bp.route('/app', endpoint='teacher_app')
@teacher_check
def teacher_app():
    user = User.query.get(session['user_id'])
    return render_template('teacherapp.html', user=user)


"""
Personal center page for teachers.
- Restricted to users with the "teacher" role.
- Displays personal details and role-specific actions.
"""


@bp.route('/center', endpoint='teacher_center')
@teacher_check
def teacher_center():
    user = User.query.get(session['user_id'])
    return render_template('teacher_personal_center.html', user=user)


"""
Library page for teachers.
- Restricted to users with the "teacher" role.
- Displays library information.
"""


@bp.route('/library')
@teacher_check
def library():
    user = User.query.get(session['user_id'])
    return render_template('library.html', user=user)


"""
Dining page for teachers.
- Restricted to users with the "teacher" role.
- Displays dining-related information.
"""


@bp.route('/dining')
@teacher_check
def dining():
    user = User.query.get(session['user_id'])
    return render_template('restaurant.html', user=user)


@bp.route('/events')
@teacher_check
def events():
    all_events = Event.query.order_by(Event.start_time).all()
    now = datetime.utcnow()
    return render_template('event.html', user=User.query.get(session['user_id']), events=all_events, now=now)


"""
Event management page for teachers.
- Restricted to users with the "teacher" role.
- Displays all events sorted by start time and highlights the current time.
"""


@bp.route('/add_event', methods=['GET', 'POST'])
@teacher_check
def add_event():
    if request.method == 'POST':
        title = request.form['title']
        location = request.form['location']
        start_time = request.form['start_time']
        end_time = request.form['end_time']
        description = request.form['description']

        new_event = Event(
            title=title,
            location=location,
            start_time=start_time,
            end_time=end_time,
            description=description,
            created_by=session['user_id']
        )
        db.session.add(new_event)
        db.session.commit()
        flash("Event added successfully!")
        return redirect(url_for('teacher.events'))

    return render_template('add_event.html', user=User.query.get(session['user_id']))

@bp.route('/event/<int:event_id>', methods=['GET'])
def event_detail(event_id):
    event = Event.query.get(event_id)
    if event is None:
        flash("Event not found.")
        return redirect(url_for('teacher.events'))

    # Render the event details with registrations if user is teacher
    return render_template('event_detail.html', event=event)

@bp.route('/exampaper_detail/<int:paper_id>')
def exampaper_detail(paper_id):
    paper = Exampaper.query.get_or_404(paper_id)

    pdf_path = paper.pdf_path.replace("\\", "/")
    return render_template('exampaper_detail.html', paper=paper, pdf_path=pdf_path)

