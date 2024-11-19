"""
Blueprint for the administrator module in the Flask application.
This file:
1. Provides routes to manage users (students, teachers, administrators, librarians, canteen staff).
2. Includes role-based filtering and retrieval of user details.
3. Implements user deletion with checks to prevent administrators from deleting themselves.

Modules imported:
- flask: For routing, templates, and sessions.
- models: ORM models for interacting with the database.
- decorators: Custom decorators, e.g., admin_check, to secure routes.
"""
from flask import Blueprint, session, flash, redirect, url_for, render_template, jsonify

from models import *
from decorators import admin_check

bp = Blueprint("administrator", __name__, url_prefix="/administrator_main")

"""
Administrator home route.
- Allows administrators to view the main dashboard.
- Includes a check to block non-admin users. Further refinement is required for guest access.
"""


@bp.route('/')
@admin_check
def administrator_main():
    user = User.query.get(session['user_id'])
    return render_template('account_manage_admin.html', user=user)


"""
Route to retrieve all student users.
- Fetches student details by joining the `User` and `Student` tables.
- Returns a JSON response with student-specific fields.
"""


@bp.route('users/students', methods=['GET'])
def get_students():
    try:
        users = db.session.query(User, Student).join(Student, User.id == Student.id).filter(
            User.role == 'student').all()

        if not users:
            return jsonify({'error': 'No students found'}), 404

        result = []
        for user, extra in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
                'department': getattr(extra, 'department', None),  # Get department field
                'timetable': getattr(extra, 'timetable', None),  # Student specific fields
                'dorm': getattr(extra, 'dorm', None),  # Student specific fields
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


"""
Route to retrieve all teacher users.
- Fetches teacher details by joining the `User` and `Teacher` tables.
- Returns a JSON response with teacher-specific fields.
"""


@bp.route('users/teachers', methods=['GET'])
def get_teachers():
    try:
        users = db.session.query(User, Teacher).join(Teacher, User.id == Teacher.id).filter(
            User.role == 'teacher').all()

        if not users:
            return jsonify({'error': 'No teachers found'}), 404

        result = []
        for user, extra in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
                'department': getattr(extra, 'department', None),  # Get department field
                'office_location': getattr(extra, 'office_location', None),  # Teacher specific fields
                'office_hours': getattr(extra, 'office_hours', None),  # Teacher specific fields
                'modules_taught': getattr(extra, 'modules_taught', None),  # Teacher specific fields
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


"""
Route to retrieve all administrator users.
- Filters users by the 'administrator' role and returns their details.
"""


@bp.route('users/administrators', methods=['GET'])
def get_administrators():
    try:
        users = db.session.query(User).filter(User.role == 'administrator').all()

        if not users:
            return jsonify({'error': 'No administrators found'}), 404

        result = []
        for user in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


"""
Route to retrieve all librarian users.
- Filters users by the 'librarian' role and returns their details.
"""


@bp.route('users/librarians', methods=['GET'])
def get_librarians():
    try:
        users = db.session.query(User).filter(User.role == 'librarian').all()

        if not users:
            return jsonify({'error': 'No librarians found'}), 404

        result = []
        for user in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


"""
Route to retrieve all canteen users.
- Filters users by the 'canteen' role and returns their details.
"""


@bp.route('users/canteens', methods=['GET'])
def get_canteens():
    try:
        users = db.session.query(User).filter(User.role == 'canteen').all()

        if not users:
            return jsonify({'error': 'No canteen users found'}), 404

        result = []
        for user in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


"""
Route to delete a user by ID.
- Includes checks to prevent administrators from deleting their own accounts.
"""


@bp.route('users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)

    if user.id == session.get('user_id') and session.get('user_role') == 'administrator':
        print("Admin is attempting to delete their own account. Deletion not allowed.")
        flash("You cannot delete your own account.", "danger")
        return jsonify({'error': "You cannot delete your own account."}), 403

    try:
        print(f"Attempting to delete user from DB: {user.id}")
        db.session.delete(user)
        db.session.commit()
        print(f"User with ID {user.id} deleted successfully.")

        # Return an empty JSON response to avoid front-end parsing errors
        return jsonify({'message': 'User deleted successfully'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
