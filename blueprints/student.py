"""
Blueprint for student module in the Flask application.
This file:
1. Provides routes specific to student-related operations.
2. Restricts access to users with the "student" role using the `student_check` decorator.
3. Includes functionalities such as personal center, app access, library, restaurant, and event viewing.

Modules imported:
- flask: For routing, session management, and rendering templates.
- models: ORM models for interacting with the database.
- datetime: For handling current date and time in the application.
- decorators: Custom decorators for role-based access control.
"""

from flask import Blueprint, session, render_template
from models import *
from datetime import datetime
from decorators import student_check
from flask import flash
from flask import url_for

bp = Blueprint("student", __name__, url_prefix="/student_main")

"""
Helper function to retrieve the logged-in user and student details.
- Returns `None, None` if the user is not logged in or does not have the "student" role.
- Queries the database for both `User` and `Student` information.
"""


def get_user_and_student():
    user_id = session.get('user_id')
    if not user_id:  # Without user_id, return tourist status directly
        return None, None

    user_role = session.get('user_role')
    if user_role in ['student', None]:  # Students or tourists are allowed to access
        user = User.query.get(user_id)  # Query users
        student = Student.query.filter_by(id=user.id).first()  # Search for students
        return user, student

    return None, None  # Illegal access


"""
Main page for students.
- Restricted to users with the "student" role.
- Displays the student main dashboard.
"""


@bp.route('/')
@student_check
def student_main():
    user, student = get_user_and_student()

    # 查询所有活动
    all_events = Event.query.order_by(Event.start_time).all()

    # 动态生成通知数据
    notifications = []
    now = datetime.utcnow()

    for event in all_events:
        if event.start_time > now:  # 仅显示未开始的活动
            notifications.append({
                "title": f"Upcoming Event: {event.title}",
                "description": f"Location: {event.location}, Start Time: {event.start_time.strftime('%Y-%m-%d %I:%M %p')}",
                "created_at": event.start_time
            })

    # 将通知数据传递给模板
    return render_template(
        'studentmain.html',
        user=user,
        student=student,
        notifications=notifications
    )


"""
Personal center page for students.
- Restricted to users with the "student" role.
- Displays personal details and role-specific actions.
"""


@bp.route('/center')
@student_check
def center():
    user, student = get_user_and_student()

    # 查询学生参加过的活动
    now = datetime.utcnow()
    if user:
        participated_events = Event.query.join(EventRegistration).filter(
            EventRegistration.user_id == user.id,
            Event.end_time < now  # 过滤已结束的活动
        ).order_by(Event.end_time.desc()).all()
    else:
        participated_events = []

    # 查询借阅的书籍
    borrowed_books = BorrowingRecord.query.filter_by(user_id=user.id).all() if user else []

    return render_template(
        'student_personal_center.html',
        user=user,
        student=student,
        participated_events=participated_events,
        borrowed_books=borrowed_books
    )


"""
Student app dashboard.
- Restricted to users with the "student" role.
- Displays the app dashboard specific to students.
"""


@bp.route('/app')
@student_check
def app():
    user, student = get_user_and_student()
    return render_template('studentapp.html', user=user, student=student)


"""
Library page for students.
- Restricted to users with the "student" role.
- Displays library information.
"""


@bp.route('/library')
@student_check
def library():
    user, _ = get_user_and_student()
    return render_template('library.html', user=user)


"""
Restaurant page for students.
- Restricted to users with the "student" role.
- Displays dining-related information.
"""


@bp.route('/restaurant')
@student_check
def restaurant():
    user, _ = get_user_and_student()
    return render_template('restaurant.html', user=user)


"""
Event management page for students.
- Restricted to users with the "student" role.
- Displays all events sorted by start time and highlights the current time.
"""


@bp.route('/events')
@student_check
def events():
    user, _ = get_user_and_student()
    all_events = Event.query.order_by(Event.start_time).all()  # Get all events
    now = datetime.utcnow()  # current time
    return render_template('event.html', user=user, events=all_events, now=now)


@bp.route('/exampaper_detail/<int:paper_id>')
def exampaper_detail(paper_id):
    paper = Exampaper.query.get_or_404(paper_id)

    pdf_path = paper.pdf_path.replace("\\", "/")
    return render_template('exampaper_detail.html', paper=paper, pdf_path=pdf_path)


@bp.route('/register_event/<int:event_id>', methods=['POST'])
@student_check
def register_event(event_id):
    user, _ = get_user_and_student()
    event = Event.query.get(event_id)

    if not event:
        flash("Event not found.")
        return render_template('event.html', user=user, events=Event.query.order_by(Event.start_time).all(),
                               now=datetime.utcnow())

    # 检查学生是否已报名
    existing_registration = EventRegistration.query.filter_by(user_id=user.id, event_id=event.id).first()
    if existing_registration:
        flash("You have already registered for this event.")
        return render_template('event.html', user=user, events=Event.query.order_by(Event.start_time).all(),
                               now=datetime.utcnow())

    # 学生报名事件
    registration = EventRegistration(user_id=user.id, event_id=event.id)
    db.session.add(registration)
    db.session.commit()

    flash("You have successfully registered for the event!")
    return render_template('event.html', user=user, events=Event.query.order_by(Event.start_time).all(),
                           now=datetime.utcnow())


@bp.route('/some_route', methods=['GET'])
@student_check
def some_route():
    user, _ = get_user_and_student()

    # 判断用户角色并跳转
    return render_template('event.html', user=user)
