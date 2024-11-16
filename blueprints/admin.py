from flask import Blueprint, session, flash, redirect, url_for, render_template, jsonify

from models import *

bp = Blueprint("admin", __name__, url_prefix="/admin_main")

@bp.route('/')
def admin_main():
    # 这里是把除了admin以外的人员拦截,但应该是还有游客访问,后面还需要调整
    if 'user_id' not in session or session.get('user_role') != 'administrator':
        flash("Access restricted to administrators only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('account_manage_admin.html', user=user)

# 获取学生用户
@bp.route('users/students', methods=['GET'])
def get_students():
    try:
        users = db.session.query(User, Student).join(Student, User.id == Student.id).filter(User.role == 'student').all()

        if not users:
            return jsonify({'error': 'No students found'}), 404

        result = []
        for user, extra in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
                'department': getattr(extra, 'department', None),  # 获取department字段
                'timetable': getattr(extra, 'timetable', None),  # 学生特有字段
                'dorm': getattr(extra, 'dorm', None),  # 学生特有字段
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 获取教师用户
@bp.route('users/teachers', methods=['GET'])
def get_teachers():
    try:
        users = db.session.query(User, Teacher).join(Teacher, User.id == Teacher.id).filter(User.role == 'teacher').all()

        if not users:
            return jsonify({'error': 'No teachers found'}), 404

        result = []
        for user, extra in users:
            user_data = {
                'id': user.id,
                'name': user.username,
                'email': user.email,
                'department': getattr(extra, 'department', None),  # 获取department字段
                'office_location': getattr(extra, 'office_location', None),  # 教师特有字段
                'office_hours': getattr(extra, 'office_hours', None),  # 教师特有字段
                'modules_taught': getattr(extra, 'modules_taught', None),  # 教师特有字段
            }
            result.append(user_data)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 获取管理员用户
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


# 获取食堂管理员用户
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


@bp.route('users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    print(user.id)
    print(session.get('user_id'))
    print(session)

    # 检查当前删除的是否是管理员本人
    if user.id == session.get('user_id') and session.get('user_role') == 'administrator':
        print(777)
        # 注销管理员的会话，让管理员飞起来
        print("Admin is attempting to delete their own account. Deletion not allowed.")
        flash("You cannot delete your own account.", "danger")
        return jsonify({'error': "You cannot delete your own account."}), 403  # 返回403 Forbidden

    try:
        # 尝试删除用户
        print(f"Attempting to delete user from DB: {user.id}")
        db.session.delete(user)
        db.session.commit()
        print(f"User with ID {user.id} deleted successfully.")

        # 返回一个空的 JSON 响应，避免前端解析错误
        return jsonify({'message': 'User deleted successfully'}), 200  # 返回一个有效的 JSON 响应

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
