import os
import re
import secrets
import sqlite3
from functools import wraps
from flask import Flask, request, session, redirect, url_for, render_template_string, flash
import bcrypt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "users.db")

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE", "0") == "1",
    PERMANENT_SESSION_LIFETIME=1800,
)

LAYOUT = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ title }} | Secure Login Demo</title>
<style>
body{font-family:Arial,sans-serif;background:#f3f5f9;margin:0;color:#172033}
main{max-width:440px;margin:8vh auto;padding:28px;background:white;border-radius:14px;box-shadow:0 8px 28px #17203318}
h1{margin-top:0;font-size:25px}label{display:block;margin:14px 0 6px;font-weight:600}
input{box-sizing:border-box;width:100%;padding:12px;border:1px solid #cbd2df;border-radius:8px}
button{margin-top:18px;width:100%;padding:12px;border:0;border-radius:8px;background:#2457d6;color:white;font-weight:700;cursor:pointer}
a{color:#2457d6}.muted{color:#667085;font-size:14px}.message{padding:10px;border-radius:8px;background:#fff4d6;margin:10px 0}
.nav{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
</style></head><body><main>
<div class="nav"><strong>🔐 Secure Login Demo</strong><span class="muted">Local practice</span></div>
{% with messages = get_flashed_messages() %}{% for message in messages %}<div class="message">{{ message }}</div>{% endfor %}{% endwith %}
{{ content|safe }}
</main></body></html>
"""

REGISTER = """
<h1>Create account</h1><p class="muted">Use a unique username and a strong practice password.</p>
<form method="post">
<input type="hidden" name="csrf_token" value="{{ csrf_token }}">
<label for="username">Username</label><input id="username" name="username" required minlength="3" maxlength="30" pattern="[A-Za-z0-9_]+" autocomplete="username">
<label for="email">Email (optional)</label><input id="email" name="email" type="email" maxlength="254" autocomplete="email">
<label for="password">Password</label><input id="password" name="password" type="password" required minlength="10" autocomplete="new-password">
<button type="submit">Register</button></form>
<p class="muted">Already registered? <a href="{{ url_for('login') }}">Log in</a></p>
<p class="muted">Password: at least 10 characters, including uppercase, lowercase and a number.</p>
"""

LOGIN = """
<h1>Welcome back</h1><form method="post">
<input type="hidden" name="csrf_token" value="{{ csrf_token }}">
<label for="username">Username</label><input id="username" name="username" required maxlength="30" autocomplete="username">
<label for="password">Password</label><input id="password" name="password" type="password" required autocomplete="current-password">
<button type="submit">Log in</button></form>
<p class="muted">New here? <a href="{{ url_for('register') }}">Create an account</a></p>
"""

DASHBOARD = """
<h1>Account dashboard</h1><p>You are logged in as <strong>{{ username }}</strong>.</p>
<p class="muted">This session uses an HTTP-only cookie and expires after inactivity.</p>
<form method="post" action="{{ url_for('logout') }}">
<input type="hidden" name="csrf_token" value="{{ csrf_token }}"><button type="submit">Log out</button></form>
"""

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT UNIQUE,
            password_hash BLOB NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")

def csrf_value():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]

def valid_csrf():
    submitted = request.form.get("csrf_token", "")
    expected = session.get("csrf_token", "")
    return bool(submitted and expected and secrets.compare_digest(submitted, expected))

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

def page(title, template, **context):
    content = render_template_string(template, csrf_token=csrf_value(), **context)
    return render_template_string(LAYOUT, title=title, content=content)

@app.get("/")
def home():
    return redirect(url_for("dashboard") if "user_id" in session else url_for("login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        if not valid_csrf():
            flash("Your form expired. Please try again.")
            return redirect(url_for("register"))
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower() or None
        password = request.form.get("password", "")
        if not re.fullmatch(r"[A-Za-z0-9_]{3,30}", username):
            flash("Username must be 3–30 characters using letters, numbers or underscore.")
            return redirect(url_for("register"))
        if email and (len(email) > 254 or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)):
            flash("Please enter a valid email address.")
            return redirect(url_for("register"))
        if (len(password) < 10 or not re.search(r"[A-Z]", password)
                or not re.search(r"[a-z]", password) or not re.search(r"\d", password)):
            flash("Password must be at least 10 characters and include uppercase, lowercase and a number.")
            return redirect(url_for("register"))
        password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        try:
            with get_db() as db:
                db.execute(
                    "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
                    (username, email, password_hash),
                )
        except sqlite3.IntegrityError:
            flash("That username or email is already registered.")
            return redirect(url_for("register"))
        flash("Account created. You can now log in.")
        return redirect(url_for("login"))
    return page("Register", REGISTER)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if not valid_csrf():
            flash("Your form expired. Please try again.")
            return redirect(url_for("login"))
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        with get_db() as db:
            user = db.execute(
                "SELECT id, username, password_hash FROM users WHERE username = ?",
                (username,),
            ).fetchone()
        if user and bcrypt.checkpw(password.encode("utf-8"), user["password_hash"]):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["csrf_token"] = secrets.token_urlsafe(32)
            session.permanent = True
            return redirect(url_for("dashboard"))
        flash("Invalid username or password.")
    return page("Login", LOGIN)

@app.get("/dashboard")
@login_required
def dashboard():
    return page("Dashboard", DASHBOARD, username=session.get("username", "User"))

@app.post("/logout")
@login_required
def logout():
    if not valid_csrf():
        flash("Your form expired. Please try again.")
        return redirect(url_for("dashboard"))
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("login"))

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
