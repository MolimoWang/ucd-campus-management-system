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
import os

from flask import Blueprint, session, flash, redirect, url_for, render_template, request, jsonify
from werkzeug.utils import secure_filename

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
    print(f"Session Data: user_id={session.get('user_id')}, user_role={session.get('user_role')}")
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


# Route to display all exam papers for the librarian
@bp.route('/exampapers')
def exampapers():
    # Ensure that the user is logged in and has the librarian role
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    # Query the database for all exam papers
    papers = Exampaper.query.all()  # Fetch all exam papers from the Exampaper table

    # Render the 'exampapers.html' template with the exam papers
    return render_template('exampapers.html', papers=papers)


# Route to view a specific exam paper's details (PDF)
@bp.route('/exampaper_detail/<int:paper_id>')
def exampaper_detail(paper_id):
    paper = Exampaper.query.get_or_404(paper_id)

    pdf_path = paper.pdf_path.replace("\\", "/")
    return render_template('exampaper_detail.html', paper=paper, pdf_path=pdf_path)


@bp.route('/api/exampapers', methods=['GET'])
def get_exampapers():
    filter_type = request.args.get('filter', '')  # Filter type (pre-2015, 2015-2020, etc.)
    page = int(request.args.get('page', 1))  # Get current page from query params (default is page 1)
    per_page = 10  # Number of items per page

    if filter_type == 'pre-2015':
        papers = Exampaper.query.filter(
            Exampaper.year < 2015
        ).order_by(
            Exampaper.title
        ).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
    elif filter_type == '2015-2020':
        papers = Exampaper.query.filter(
            Exampaper.year >= 2015,
            Exampaper.year <= 2020
        ).order_by(
            Exampaper.title
        ).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
    elif filter_type == '2020-2024':
        papers = Exampaper.query.filter(
            Exampaper.year >= 2020,
            Exampaper.year <= 2024
        ).order_by(
            Exampaper.title
        ).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
    else:
        papers = Exampaper.query.order_by(
            Exampaper.title
        ).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
    result = [{"id": paper.id, "title": paper.title, "year": paper.year} for paper in papers.items]

    # Return the response as a JSON object
    return jsonify({
        "papers": result,
        "has_next": papers.has_next,  # Whether there is a next page
        "has_prev": papers.has_prev,  # Whether there is a previous page
        "next_page": papers.next_num,  # Next page number
        "prev_page": papers.prev_num,  # Previous page number
    })


# Route to delete a specific exam paper
@bp.route('/delete_exampaper/<int:paper_id>', methods=['POST'])
def delete_exampaper(paper_id):
    paper = Exampaper.query.get_or_404(paper_id)

    # Get the relative path of the file
    pdf_file_path = os.path.join(paper.pdf_path)

    # Print the file path for debugging
    print(f"Attempting to delete: {pdf_file_path}")

    # Get the absolute path of the file
    absolute_pdf_file_path = os.path.abspath(pdf_file_path)

    # Print the absolute path to ensure it's correct
    print(f"Absolute path: {absolute_pdf_file_path}")

    # Check if the file exists and delete it
    if os.path.exists(absolute_pdf_file_path):
        try:
            os.remove(absolute_pdf_file_path)  # Delete the file
            flash(f"PDF file {paper.pdf_path} deleted successfully.")
        except Exception as e:
            flash(f"Error deleting file: {e}")
            print(f"Error deleting file: {e}")
    else:
        flash(f"PDF file {paper.pdf_path} not found.")

    # Delete the record from the database
    db.session.delete(paper)
    db.session.commit()

    flash("Exampaper deleted successfully.")
    return redirect(url_for('librarian.manage_exampapers'))


@bp.route('/manage_exampapers')
def manage_exampapers():
    # Ensure the user is logged in and has librarian role
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    # Get all exam papers from the database
    papers = Exampaper.query.all()

    return render_template('manage_exampapers.html', papers=papers)


@bp.route('/library_management')
def library_management():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    return render_template('library-management.html')


# The route to show the form and process the file upload
@bp.route('/add_exampaper', methods=['GET', 'POST'])
def add_exampaper():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    if request.method == 'POST':
        # Get the form data
        title = request.form.get('title')
        year = request.form.get('year')
        pdf_file = request.files.get('pdf_file')

        # Validate the form data
        if not title or not year or not pdf_file:
            flash("All fields are required.")
            return redirect(url_for('librarian.add_exampaper'))

        # Check if the file is a PDF
        if not pdf_file.filename.endswith('.pdf'):
            flash("Only PDF files are allowed.")
            return redirect(url_for('librarian.add_exampaper'))

        # Save the file to the 'static/pdf' directory
        pdf_filename = secure_filename(pdf_file.filename)
        pdf_path = os.path.join('static', 'pdf', pdf_filename)
        pdf_file.save(pdf_path)

        # Save the new exam paper in the database
        new_paper = Exampaper(title=title, year=int(year), pdf_path=pdf_path)
        db.session.add(new_paper)
        db.session.commit()

        flash("Exam paper added successfully.")
        return redirect(url_for('librarian.manage_exampapers'))

    return render_template('add_exampaper.html')
