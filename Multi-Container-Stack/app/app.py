import os
import time

import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)
DATABASE_URL = os.environ["DATABASE_URL"]


def connect_with_retry(attempts=20, delay=2):
    last_error = None
    for _ in range(attempts):
        try:
            return psycopg2.connect(DATABASE_URL)
        except psycopg2.OperationalError as exc:
            last_error = exc
            time.sleep(delay)
    raise last_error


def initialize_database():
    with connect_with_retry() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS visit_counter (
                    id INTEGER PRIMARY KEY,
                    visits BIGINT NOT NULL
                )
            """)
            cursor.execute("""
                INSERT INTO visit_counter (id, visits)
                VALUES (1, 0)
                ON CONFLICT (id) DO NOTHING
            """)


@app.get("/")
def home():
    return jsonify(
        message="Multi-container Flask + PostgreSQL service",
        endpoints=["/health", "/visits"]
    )


@app.get("/health")
def health():
    try:
        with psycopg2.connect(DATABASE_URL, connect_timeout=3) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
        return jsonify(status="ok", database="connected"), 200
    except psycopg2.Error:
        return jsonify(status="error", database="unavailable"), 503


@app.get("/visits")
def visits():
    with connect_with_retry() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                UPDATE visit_counter
                SET visits = visits + 1
                WHERE id = 1
                RETURNING visits
            """)
            count = cursor.fetchone()[0]
    return jsonify(visits=count)


initialize_database()
