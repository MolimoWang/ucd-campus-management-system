from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *

bp = Blueprint("teacher", __name__, url_prefix="/teacher_main")

@bp.route('/')
def teacher_main():
    if 'user_id' not in session or session.get('user_role') != 'teacher':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('teachermain.html', user=user)