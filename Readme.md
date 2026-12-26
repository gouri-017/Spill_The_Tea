# SpillTheTea

A Flask-based blogging platform that allows users to create accounts, publish and manage blog posts, customize their profiles, and explore content through a simple web interface.

## Features

- **User Authentication:** User registration, login, and logout.
- **Profile Management:** Update account details and profile pictures.
- **Blog Posts:** Create, view, update, and delete posts.
- **Pagination:** Browse posts across multiple pages.
- **Password Reset:** Password recovery functionality through email.
- **Custom Error Pages:** Dedicated error handlers for common HTTP errors.
- **Contact Page:** A contact form interface.
- **Flask Blueprints:** Organized application structure for better code maintainability.

## Tech Stack

- **Backend:** Python, Flask
- **Database:** Flask-SQLAlchemy, SQLite
- **Authentication:** Flask-Login
- **Forms and Validation:** Flask-WTF, WTForms
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Templating:** Jinja2

## Project Structure

```text
blogwebsite/
│
├── server.py
│
└── SpillTheTea/
    ├── __init__.py
    ├── config.py
    ├── user_models.py
    │
    ├── errors/
    ├── main/
    ├── posts/
    ├── users/
    │
    ├── static/
    │   ├── profile_pics/
    │   ├── styles.css
    │   └── script.js
    │
    └── templates/
        ├── errors/
        └── ...
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/gouri-017/Spill_The_Tea.git
cd Spill_The_Tea
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Configure the environment variables required by `SpillTheTea/config.py` for email and other application settings.

Keep credentials and secret keys outside the repository. Do not commit your `.env` file.

### 5. Run the application

```bash
python server.py
```

Open the local address displayed in your terminal.

### Database

The application uses SQLite. The database file is generated locally when the application initializes. No pre-existing database file is required.

## Future Improvements

- Verify and complete contact form email functionality.
- Improve input validation and error handling.
- Deploy the application for public access.
- Improve the user interface and overall experience.

## About

I developed SpillTheTea as a hands-on project to explore Flask application development, user authentication, database integration, CRUD operations, and modular application architecture.