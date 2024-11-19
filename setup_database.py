"""
Database management script for Flask application.
This file:
1. Checks if the database exists; if not, creates it.
2. Resets the database structure and data using an SQL file.
3. Utilizes SQLAlchemy utilities and subprocess for database operations.

Modules imported:
- sqlalchemy_utils: Provides functions to check and create databases.
- sqlalchemy: Used to create an engine for database connections.
- config: Custom configuration module containing database connection details.
- os: For handling file paths.
- subprocess: For executing SQL files via command-line.

Note:
- The `stage3.sql` file should contain the SQL script to set up the database schema and initial data.
"""
from sqlalchemy_utils import database_exists, create_database
from sqlalchemy import create_engine
import config
import os
import subprocess

# Retrieve database URI from config
DATABASE_URI = config.SQLALCHEMY_DATABASE_URI
SQL_FILE_PATH = os.path.join(os.path.dirname(__file__), 'stage3.sql')  # Path to SQL file

"""
Function to create the database if it does not exist.
- Uses SQLAlchemy utilities to check and create the database.
- Calls `reset_database` to apply the schema and initial data.
"""


def create_database_if_not_exists():
    engine = create_engine(DATABASE_URI)
    # Check if the database exists
    if not database_exists(engine.url):
        print(f"Database '{config.DATABASE}' does not exist. Creating the database...")
        create_database(engine.url)
        print(f"Database '{config.DATABASE}' does not exist. Creating the database...")
        reset_database()
    else:
        print(f"Database '{config.DATABASE}' already exists. Resetting database structure and data...")
        reset_database()


"""
Function to reset the database.
- Executes an SQL file to set up the schema and populate initial data.
- Uses `subprocess` to run the SQL script via a MySQL command.
"""


def reset_database():
    if os.path.exists(SQL_FILE_PATH):
        print("Resetting database structure and data using the SQL file...")
        command = f'mysql -u {config.USERNAME} -p{config.PASSWORD} -h {config.HOSTNAME} {config.DATABASE} < "{SQL_FILE_PATH}"'
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print("Database reset successfully.")
        else:
            print(f"Error occurred while resetting the database: {result.stderr}")
    else:
        print(f"SQL file '{SQL_FILE_PATH}'not found. Ensure the file exists in the project root directory.")


# Execute database creation or reset
if __name__ == "__main__":
    create_database_if_not_exists()
