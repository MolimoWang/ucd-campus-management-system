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

from flask import Blueprint, session, flash, redirect, url_for, render_template, request, jsonify, Flask
from werkzeug.utils import secure_filename
from sqlalchemy.exc import IntegrityError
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

"""
Library Management Page
We have:
1. Book Types(Categories) Managements;
2. Books Managemens;
3. Borrow / Return Records View;
4. Exam papers Managements;
"""

"""
1. Book Types(Categories) Managements;
"""

# Route to display all book types for the librarian
@bp.route('/bookTypes', methods=['GET', 'POST'])
def bookTypes():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'add':
            # Add new type
            type_name = request.form['new_type_name']
            new_type = BookType(type_name=type_name)
            db.session.add(new_type)
            db.session.commit()
            flash("Book type added successfully.")


        elif action == 'delete':

            # Delete type
            type_id = request.form['type_id']
            type_to_delete = BookType.query.get(type_id)
            if type_to_delete:
                db.session.delete(type_to_delete)
                db.session.commit()
                flash("Book type deleted successfully.")

        elif action == 'rename':
            # Rename type
            type_id = request.form['type_id']
            new_name = request.form['new_type_name']
            type_to_rename = BookType.query.get(type_id)
            if type_to_rename:
                type_to_rename.type_name = new_name
                db.session.commit()
                flash("Book type renamed successfully.")

        return redirect(url_for('librarian.bookTypes'))

    # Query the database for all book types
    types = BookType.query.all()

    # Render the 'bookTypes.html' template with the fetched types
    return render_template('bookTypes.html', types=types)

"""
2. Books Managements;
"""


# Route to display all books for the librarian
@bp.route('/manage_books')
def manage_books():
    # Ensure that the user is logged in and has the librarian role
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    # Query the database for all books
    books = Book.query.all()

    # Render the 'manage_books.html' template with the books
    return render_template('manage_books.html', books=books)

# Route to display the form for adding or editing a book
@bp.route('/book', methods=['GET', 'POST'])  # Add Book route
@bp.route('/book/<int:book_id>', methods=['GET', 'POST'])  # Edit Book route
def book(book_id=None):
    # Ensure that the user is logged in and has the librarian role
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    if book_id:
        # Edit Book route
        book = Book.query.get_or_404(book_id)
    else:
        # Add Book route
        book = None

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        author = request.form['author']
        published_year = request.form['published_year']

        if book:
            # Update the existing book
            book.title = title
            book.description = description
            book.author = author
            book.published_year = published_year
            db.session.commit()
            flash('Book updated successfully!')
        else:
            # Create a new book
            new_book = Book(
                title=title,
                description=description,
                author=author,
                published_year=published_year,
                is_borrowed=False
            )
            db.session.add(new_book)
            db.session.commit()
            flash('Book added successfully!')

        return redirect(url_for('librarian.manage_books'))

    return render_template('book_form.html', book=book)

# Route to delete a book

@bp.route('/delete_book/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    # Ensure that the user is logged in and has the librarian role
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    book = Book.query.get_or_404(book_id)

    # Delete the book from the database
    db.session.delete(book)
    db.session.commit()

    flash('Book deleted successfully!')
    return redirect(url_for('librarian.manage_books'))


"""
3. Manage Books to Types;
"""


# Route to manage Books to Types (display all books with their types)
@bp.route('/manage_books_types')
def manage_books_types():
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    # Get all books with their associated types using BookToType
    books_with_types = []
    books = Book.query.all()

    for book in books:
        # Get the type IDs for the current book
        book_types = BookToType.query.filter_by(book_id=book.id).all()
        types = [BookType.query.get(bt.type_id).type_name for bt in book_types]  # Get type names from BookType

        books_with_types.append({
            'book': book,
            'types': types if types else ['No types assigned']
        })

    return render_template('manage_books_types.html', books_with_types=books_with_types)
@bp.route('/edit_book_types/<int:book_id>', methods=['GET', 'POST'])
def edit_book_types(book_id):
    if 'user_id' not in session or session.get('user_role') != 'librarian':
        flash("Access restricted to librarians only.")
        return redirect(url_for('auth.login'))

    book = Book.query.get_or_404(book_id)
    all_types = BookType.query.all()  # Get all book types
    current_types = [bt.type_id for bt in BookToType.query.filter_by(book_id=book_id).all()]  # Get current types associated with the book

    if request.method == 'POST':
        # Handle type removal (unassign types)
        if 'remove_type' in request.form:
            type_id = request.form['remove_type']
            book_type = BookToType.query.filter_by(book_id=book_id, type_id=type_id).first()
            if book_type:
                db.session.delete(book_type)
                db.session.commit()
                return jsonify({'success': True})

        selected_types = request.form.getlist('selected_types')
        book_types = BookToType.query.filter(BookToType.book_id == book_id).all()

        # Remove unselected types
        for book_type in book_types:
            if str(book_type.type_id) not in selected_types:
                db.session.delete(book_type)

        # Add new selected types (Check for duplicates before adding)
        duplicate_types = []  # Track types that are already assigned to the book
        for type_id in selected_types:
            if type_id not in current_types:
                existing_entry = BookToType.query.filter_by(book_id=book_id, type_id=type_id).first()
                if existing_entry:  # If it exists, add to duplicate_types list
                    duplicate_types.append(type_id)
                else:
                    new_book_type = BookToType(book_id=book_id, type_id=type_id)
                    db.session.add(new_book_type)
                    current_types.append(type_id)  # Update current_types to prevent future duplicates

        # Commit changes
        db.session.commit()

        if duplicate_types:
            flash(f"The following types are already assigned to this book: {', '.join(duplicate_types)}", 'error')
        else:
            flash("Book types updated successfully!")

        return redirect(url_for('librarian.edit_book_types', book_id=book_id))

    # Get available types to add
    available_types = [type for type in all_types if type.id not in current_types]

    return render_template('edit_book_types.html', book=book, all_types=all_types,
                           current_types=current_types, available_types=available_types)


# Get all books (with pagination)
@bp.route('/api/books', methods=['GET'])
def get_books():
    page = request.args.get('page', 1, type=int)
    per_page = 10
    books = Book.query.paginate(page=page, per_page=per_page, error_out=False)
    print("Books fetched:", books.items)

    if not books.items:
        print("No books found for this page.")
        return jsonify({
            'books': [],
            'has_prev': books.has_prev,
            'has_next': books.has_next,
            'prev_page': books.prev_num,
            'next_page': books.next_num
        })

    return jsonify({
        'books': [{'id': book.id, 'title': book.title, 'author': book.author} for book in books.items],
        'has_prev': books.has_prev,
        'has_next': books.has_next,
        'prev_page': books.prev_num,
        'next_page': books.next_num
    })


# Get all book types
@bp.route('/api/book-types', methods=['GET'])
def get_book_types():
    book_types = BookType.query.all()
    return jsonify([{'id': bt.id, 'type_name': bt.type_name} for bt in book_types])

# Get books by type (with pagination)
@bp.route('/api/books/<int:type_id>', methods=['GET'])
def get_books_by_type(type_id):
    page = request.args.get('page', 1, type=int)
    per_page = 10
    book_ids = [bt.book_id for bt in BookToType.query.filter_by(type_id=type_id).all()]
    books = Book.query.filter(Book.id.in_(book_ids)).paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        'books': [{'id': book.id, 'title': book.title, 'author': book.author} for book in books.items],
        'has_prev': books.has_prev,
        'has_next': books.has_next,
        'prev_page': books.prev_num,
        'next_page': books.next_num
    })


@bp.route('/book_detail/<int:book_id>', methods=['GET'])
def book_detail(book_id):
    # Get the book with the given ID
    book = Book.query.get(book_id)
    if book is None:
        return redirect(url_for('librarian.library_management'))

    # Fetch the types of the book using the BookToType relationship
    book_types = db.session.query(BookType).join(BookToType).filter(BookToType.book_id == book_id).all()

    # Extract type names
    book_type_names = [book_type.type_name for book_type in book_types]

    return render_template('book_detail.html', book=book, book_types=book_type_names)

"""
4. Borrow and Return Managements;
"""


@bp.route('/borrow_book/<int:book_id>', methods=['POST'])
def borrow_book(book_id):
    print(session)

    # Check if user is logged in (if user_id exists in session)
    if 'user_id' not in session or session['user_id'] is None:
        flash("Access restricted to logged-in users.")
        return redirect(url_for('auth.login'))  # Redirect to login page for visitors

    # Get the book to borrow
    book = Book.query.get(book_id)
    # Check if the book is already borrowed
    if book.is_borrowed:
        flash("This book has already been borrowed.")
        return redirect(url_for('librarian.book_detail', book_id=book_id))

    # Mark the book as borrowed
    book.is_borrowed = True
    db.session.commit()

    # Create a new borrowing record for logged-in users only
    try:
        # Create borrowing record for logged-in users
        borrowing_record = BorrowingRecord(user_id=session['user_id'], book_id=book.id)
        db.session.add(borrowing_record)
        db.session.commit()
        flash("You have successfully borrowed the book!")
    except IntegrityError as e:
        db.session.rollback()  # Rollback the transaction in case of error
        flash("An error occurred while borrowing the book. Please try again.")

    return redirect(url_for('librarian.book_detail', book_id=book_id))

@bp.route('/borrow_return_records', methods=['GET'])
def borrow_return_records():
    # Determine which records to display (borrow or return)
    record_type = request.args.get('type', 'borrow')  # Default to 'borrow'

    if record_type == 'borrow':
        records = BorrowingRecord.query.all()
        record_label = 'Borrowing Records'
    else:
        records = ReturningRecord.query.all()
        record_label = 'Returning Records'

    # Prepare data to display
    data = []
    for record in records:
        # Retrieve user and book information
        user = User.query.get(record.user_id)
        book = Book.query.get(record.book_id)

        # For borrow records, we also need to get the return status
        if record_type == 'borrow':
            return_status = book.is_borrowed  # Book's borrowing status
            return_status_text = 'Not Returned' if return_status else 'Returned'
        else:
            return_status_text = 'Returned'  # For return records, it is always returned

        data.append({
            'user': user.username,
            'book': book.title,
            'date': record.borrowed_at if record_type == 'borrow' else record.returned_at,
            'status': return_status_text if record_type == 'borrow' else None  # No status for return records
        })

    return render_template('borrow_return_records.html', records=data, record_label=record_label)

"""
5. Exam Papers Managements;
"""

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
