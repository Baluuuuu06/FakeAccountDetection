# Fake Account Detection

A Flask-based educational social-media dashboard with authentication, image uploads, account moderation, and explainable risk scoring. The score uses account age, posting frequency, comment keywords and engagement ratios; it is a heuristic, not a trained classifier.

## Features

- User registration and login
- Image upload and posting
- Like and comment on posts
- Responsive design with Tailwind CSS
- SQLite database for data storage

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Baluuuuu06/FakeAccountDetection.git
cd FakeAccountDetection
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the required packages:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure you're in the project directory and your virtual environment is activated. Set a persistent, randomly generated `SECRET_KEY` in your environment (required for deployment; local fallback sessions expire on restart).

2. Create or rotate the administrator password locally (the bundled demo data is not production-safe):
```bash
flask --app app set-admin-password
```
For first-run demo seeding, set `ADMIN_PASSWORD` in your environment (at least 12 characters) before running `python app.py` instead. Never commit passwords or expose the demo database publicly.

3. Run the Flask application:
```bash
python app.py
```

4. Open your web browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
FakeAccountDetection/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── static/            # Static files (images, CSS, etc.)
│   └── uploads/       # User uploaded images
├── templates/         # HTML templates
│   ├── base.html      # Base template
│   ├── index.html     # Home page
│   ├── login.html     # Login page
│   ├── register.html  # Registration page
│   └── create_post.html # Create new post page
└── instance/         # Instance-specific files
    └── instagram.db  # SQLite database
```

## Usage

1. Register a new account
2. Log in with your credentials
3. Create new posts by uploading images and adding captions
4. Like and comment on other users' posts
5. View your feed on the home page

## Security Notes

- The application uses SQLite for simplicity, but for production use, consider using a more robust database like PostgreSQL
- Passwords are hashed using Werkzeug's security functions
- File uploads are restricted to image files only
- Set `SECRET_KEY` using deployment environment variables; rotate any previously exposed credentials and rebuild the database before production use.

## Contributing

Feel free to submit issues and enhancement requests! 