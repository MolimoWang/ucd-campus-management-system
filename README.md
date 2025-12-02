# Amazing UCD Campus Portal

A multi-role campus management portal for Amazing University College Dublin built with Flask.  
This system provides an integrated web interface for students, teachers, librarians, canteen staff, and system administrators to manage daily campus activities, events, library services, cafeteria operations, and user accounts.

> This project was developed as part of COMP3019J (WEB group 22).

---

## Features

### User Roles

- **Student**
  - Login / register with student ID
  - View personal information and schedule
  - Register for campus events
  - View and manage borrowed library books

- **Teacher**
  - Manage published events and activities
  - Post announcements
  - Access academic and teaching resources

- **Librarian**
  - Manage book categories and book information
  - Handle borrowing records and requests
  - View and maintain library operations

- **Canteen Staff**
  - Manage and update daily menus
  - Configure popular dishes and today’s special
  - View feedback from diners

- **System Administrator**
  - Manage all user accounts (students, teachers, librarians, canteen staff, admins)
  - Access library, cafeteria, and event management back-office pages
  - Global access control and system configuration

---

## Main Modules

### Authentication (Login / Register)

- Unified login page for all roles
- Only students can self-register via student ID
- Other roles obtain accounts from the administrator
- Implemented with:
  - **Flask-WTF** for form handling and validation
  - **Flask-Login** for authentication and session login status
  - **SQLAlchemy** for database storage of users and roles

### Role-Based Main Pages

After logging in, each user is redirected to their own **Main Page**:

- Student Main Page
- Teacher Main Page
- Librarian Main Page
- Canteen Staff Main Page

These pages typically include:

- A calendar with **today’s date highlighted**
- Basic personal information and quick links
- Entry points to personal center and application pages

Different role dashboards are separated using **Flask Blueprints**, which keeps the code modular and easier to maintain. JavaScript is used on the front end to highlight the current date and display the last login time.

### Personal Center

Each role has its own **Personal Center** to manage personal information and role-specific data.  

- Implemented using separate Blueprints per role
- Protected with **Flask-Session** to ensure proper access control
- Only authenticated users with the correct role can access their corresponding center

### Application Page

A shared **Application Navigation Page** allows logged-in users (students, teachers, librarians, canteen staff) to access different functional modules:

- **Library**
  - Book lists and exam papers
  - Links to library resources
- **Restaurant**
  - Restaurant view with dishes and menu entries
- **Events**
  - Event list (upcoming & past)
  - Event registration for eligible users

Some actions are restricted to logged-in users, and access is further controlled using Flask sessions.

### Management Pages

Back-office management views are shared between **system administrators** and specific staff roles:

- **Library Management** (Admin + Librarian)
  - Manage book categories
  - Manage book information
  - View and edit borrowing records

- **Cafeteria Management** (Admin + Canteen Staff)
  - Manage popular dishes
  - Manage today’s dishes
  - Update and maintain daily menus

- **Event Management** (Admin + Teacher)
  - Create new events
  - View upcoming events
  - Edit or delete events

All management routes are protected by role-based access checks using Flask sessions and `@app.before_request`.

### Personalization

The portal offers simple personalization options:

- **Background Color**
  - Default white theme
  - Time-based theme: white in daytime, black at night
  - User-selected colors from a predefined palette
  - Choices are stored in **Flask-Session** so preferences persist during the session

- **Font Size**
  - Users can adjust font size within a reasonable range
  - Prevents extreme sizes that would break the layout
  - Preferences are also stored via **Flask-Session**

---

## Tech Stack

- **Backend**
  - Python
  - Flask
  - Flask-WTF
  - Flask-Login
  - Flask-Session
  - SQLAlchemy

- **Frontend**
  - HTML / CSS
  - JavaScript (for dynamic UI, calendar highlighting, last login time, etc.)

- **Architecture**
  - Flask **Blueprints** for modular separation of roles (student, teacher, librarian, canteen staff, admin)
  - Session-based role and permission management

---

## Project Structure (example)

> The actual structure may differ slightly, but a typical layout looks like this:

```text
amazing-ucd-campus-portal/
├─ app.py                # Flask application entry
├─ config.py             # Configuration (secret key, DB URI, session type, etc.)
├─ /models               # SQLAlchemy models (User, Role, Books, Events, Menu, etc.)
├─ /blueprints
│   ├─ /student          # Student routes, views, forms
│   ├─ /teacher          # Teacher routes, views, forms
│   ├─ /librarian        # Librarian routes, views, forms
│   ├─ /canteen          # Canteen staff routes, views, forms
│   └─ /admin            # Administrator routes, views, forms
├─ /templates            # Jinja2 HTML templates
├─ /static
│   ├─ /css              # Stylesheets
│   ├─ /js               # JavaScript files
│   └─ /img              # Images and icons
└─ requirements.txt      # Python dependencies
