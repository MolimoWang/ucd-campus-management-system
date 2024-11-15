from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *

bp = Blueprint("canteen", __name__, url_prefix="/canteen_main")

@bp.route('/')
def canteen_main():
    if 'user_id' not in session or session.get('user_role') != 'canteen':
        flash("Access restricted to canteen staff only.")
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    return render_template('canteen_staff_personal_center.html', user=user)