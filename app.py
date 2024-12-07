"""
Main Flask application file for managing the entire project.
This file:
1. Initializes the Flask app and configures it with the required settings.
2. Registers blueprints for different modules (authentication, administration, etc.).
3. Sets up database integration and migration.
4. Provides context processors and before-request hooks for user session handling.

Modules imported:
- config: Custom configuration for the Flask app.
- flask: Flask framework for routing, templates, sessions, and more.
- exts: External extensions such as the database.
- models: ORM models representing database tables.
- werkzeug.security: Functions for secure password handling.
- blueprints: Modular blueprints for different application roles and features.
"""

import config
from flask import Flask, session, g, redirect, url_for, flash, current_app, request
from models import *
from flask_migrate import Migrate
from util_log import log_config

from blueprints.auth import bp as auth_bp
from blueprints.administrator import bp as admin_bp
from blueprints.canteen import bp as canteen_bp
from blueprints.librarian import bp as librarian_bp
from blueprints.student import bp as student_bp
from blueprints.teacher import bp as teacher_bp

app = Flask(__name__)

# Binding profile
app.config.from_object(config)
log_config(app)

db.init_app(app)


migrate = Migrate(app, db)

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(canteen_bp)
app.register_blueprint(librarian_bp)
app.register_blueprint(student_bp)
app.register_blueprint(teacher_bp)

"""
    Hook executed before every request.
    Checks if the user is logged in by retrieving their user ID from the session.
    If the user is logged in, the user object is stored in Flask's 'g' global variable.
    """


@app.before_request
def my_before_request():
    user_id = session.get("user_id")
    if user_id:
        user = User.query.get(user_id)
        setattr(g, "user", user)
    else:
        setattr(g, "user", None)


"""
Context processor to make the user object globally available in templates.
Returns the current user stored in Flask's 'g' global variable.
"""


@app.context_processor
def my_context_processor():
    return {"user": g.user}


@app.errorhandler(404)
def page_not_found(e):
    user_id = session.get('user_id')
    requested_url = request.path
    flash("Page not found and jump back to the corresponding main page.")

    if user_id:
        user_role = session.get('user_role')
        user_name = session.get('user_name')
        current_app.logger.error(f"{user_role} {user_name} attempted to access a non-existent page: {requested_url}")
        return redirect(url_for(f"{user_role}.{user_role}_main"))
    else:
        current_app.logger.error("Anonymous guest attempted to access a non-existent page.")
        return redirect(url_for('auth.login'))


if __name__ == '__main__':
    app.run(debug=True)
