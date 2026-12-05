# Secure Login System

A beginner-friendly defensive cybersecurity project built with Python, Flask, SQLite and bcrypt.

## Features
- User registration and login
- Password hashing with bcrypt (no plain-text password storage)
- SQLite database with parameterized SQL queries
- Username, email and password validation
- Session authentication and logout
- HTTP-only, SameSite=Lax session cookies
- CSRF tokens on registration, login and logout forms
- Generic login failure message

## Requirements
- Python 3.10 or newer
- pip

## Run locally

1. Open a terminal in this folder.
2. Create and activate a virtual environment:

   Windows:
       py -m venv .venv
       .venv\Scripts\activate

   macOS/Linux:
       python3 -m venv .venv
       source .venv/bin/activate

3. Install packages:
       pip install -r requirements.txt

4. Start the app:
       python app.py

5. Open http://127.0.0.1:5000 and create a practice account.

The SQLite database (users.db) is created automatically.

## Security notes
- The app binds to 127.0.0.1 and is intended for local learning only.
- The Flask development server is not suitable for public deployment.
- For real deployment, use HTTPS, a production WSGI server, a securely managed random SECRET_KEY, secure cookies, rate limiting, monitoring and a security review.
- Set COOKIE_SECURE=1 only when serving over HTTPS.
- Do not use real or reused passwords in this practice project.
- This is an educational mini-project, not a production-ready authentication service.
