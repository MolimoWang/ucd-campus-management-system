from flask import Blueprint, session, flash, redirect, url_for, render_template

from models import *

bp = Blueprint("librarian", __name__, url_prefix="/librarian_main")

@bp.route('/')
def librarian_main():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    return render_template('librarianmian.html', user=user)