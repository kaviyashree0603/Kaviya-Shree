import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>My First Cloud App</title>
        <style>
          body { font-family: Arial, sans-serif; max-width: 720px; margin: 12vh auto; padding: 24px; line-height: 1.6; color: #243047; }
          main { border: 1px solid #dce3ee; border-radius: 16px; padding: 28px; }
          code { background: #eef2f8; padding: 3px 7px; border-radius: 5px; }
        </style>
      </head>
      <body>
        <main>
          <h1>My First Cloud Deployment ☁️</h1>
          <p>This Python Flask application is running on a cloud hosting platform.</p>
          <p>Check the <code>/health</code> endpoint to see the application's status.</p>
        </main>
      </body>
    </html>
    """

@app.get("/health")
def health():
    return jsonify(status="healthy", service="cloud-architecture-demo"), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
