"""
Database models for the Flask application.
This file:
1. Defines database tables using SQLAlchemy ORM.
2. Implements relationships for users, students, teachers, events, cafeteria menus, books, and borrowing records.
3. Provides default values and constraints to ensure data integrity.

Modules imported:
- exts.db: SQLAlchemy instance for database interactions.
- datetime: Used for timestamp fields.
"""
from exts import db
from datetime import datetime

"""
User model:
- Represents general users of the system.
- Fields:
  - id: Primary key.
  - username: User's display name.
  - email: Unique email for login.
  - password_hash: Hashed password for authentication.
  - role: Role of the user (e.g., student, teacher, librarian).
  - created_at: Timestamp when the user was created.
"""


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # 反向关系
    events_registered = db.relationship('EventRegistration', back_populates='user')


"""
Student model:
- Extends the User model for student-specific fields.
- Fields:
  - id: Foreign key referencing User.
  - timetable: Student's timetable (default: empty string).
  - dorm: Dormitory information (default: "null").
  - department: Department of the student (default: "null").
"""


class Student(db.Model):
    id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'), primary_key=True)
    timetable = db.Column(db.String(200), default='')  # The default value is an empty string
    dorm = db.Column(db.String(100), default="null")
    department = db.Column(db.String(100), default="null")


"""
Student model:
- Extends the User model for student-specific fields.
- Fields:
  - id: Foreign key referencing User.
  - timetable: Student's timetable (default: empty string).
  - dorm: Dormitory information (default: "null").
  - department: Department of the student (default: "null").
"""


class Teacher(db.Model):
    id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'), primary_key=True)
    office_location = db.Column(db.String(100))
    office_hours = db.Column(db.String(100))
    modules_taught = db.Column(db.String(200))
    department = db.Column(db.String(100), default="null")


"""
CafeteriaMenu model:
- Represents daily cafeteria menu.
- Fields:
  - id: Primary key.
  - date: Date of the menu.
  - dishes: Textual description of the dishes.
  - staff_id: Foreign key referencing User (canteen staff).
"""


class CafeteriaMenu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    dishes = db.Column(db.Text, nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)


"""
Event model:
- Represents events created by users.
- Fields:
  - id: Primary key.
  - title: Title of the event.
  - location: Event location.
  - start_time: Event start time.
  - end_time: Event end time.
  - description: Optional description of the event.
  - created_by: Foreign key referencing User (event creator).
"""


class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    location = db.Column(db.String(255))
    start_time = db.Column(db.DateTime)
    end_time = db.Column(db.DateTime)
    description = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))

    registrations = db.relationship('EventRegistration', back_populates='event')


"""
EventParticipants model:
- Represents the many-to-many relationship between events and participants.
- Fields:
  - event_id: Foreign key referencing Event.
  - participant_id: Foreign key referencing User.
"""


class EventParticipants(db.Model):
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), primary_key=True)
    participant_id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)


"""
Book model:
- Represents books in the library.
- Fields:
  - id: Primary key.
  - title: Title of the book.
  - description: Optional description of the book.
  - author: Author of the book.
  - published_year: Year the book was published.
"""


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    author = db.Column(db.String(100), nullable=False)
    published_year = db.Column(db.Integer)
    is_borrowed = db.Column(db.Boolean, default=False)  # New field to track borrowing status

"""
Book model:
- Represents books in the library.
- Fields:
  - id: Primary key.
  - title: Title of the book.
  - description: Optional description of the book.
  - author: Author of the book.
  - published_year: Year the book was published.
"""


class BookType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    type_name = db.Column(db.String(100), nullable=False)


"""
BookToType model:
- Represents the many-to-many relationship between books and book types.
- Fields:
  - book_id: Foreign key referencing Book.
  - type_id: Foreign key referencing BookType.
"""


class BookToType(db.Model):
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), primary_key=True)
    type_id = db.Column(db.Integer, db.ForeignKey('book_type.id'), primary_key=True)

    __table_args__ = (db.UniqueConstraint('book_id', 'type_id', name='_book_type_uc'),)


"""
BorrowingRecord model:
- Represents borrowing records for books.
- Fields:
  - id: Primary key.
  - user_id: Foreign key referencing User (borrower).
  - book_id: Foreign key referencing Book.
  - borrowed_at: Timestamp when the book was borrowed.
"""


class BorrowingRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    borrowed_at = db.Column(db.DateTime, default=datetime.utcnow)
  # Relationships
    user = db.relationship('User', backref='borrow_records')
    book = db.relationship('Book', backref='borrow_records')

"""
BorrowingRecord model:
- Represents borrowing records for books.
- Fields:
  - id: Primary key.
  - user_id: Foreign key referencing User (borrower).
  - book_id: Foreign key referencing Book.
  - borrowed_at: Timestamp when the book was borrowed.
"""


class ReturningRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    returned_at = db.Column(db.DateTime, nullable=False)
 # Relationships
    user = db.relationship('User', backref='return_records')
    book = db.relationship('Book', backref='return_records')

class Exampaper(db.Model):
    __tablename__ = 'exampaper'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    pdf_path = db.Column(db.String(255), nullable=False)

    def __repr__(self):
        return f'<Exampaper {self.title} ({self.year})>'


# The EventRegistration table is used to store events for which students register
class EventRegistration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'))
    event_id = db.Column(db.Integer, db.ForeignKey('event.id', ondelete='CASCADE'))

    # Define inverse relation
    user = db.relationship('User', back_populates='events_registered')
    event = db.relationship('Event', back_populates='registrations')
