import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Chemin de la base de données configurable via variable d'environnement
DB_PATH = os.getenv("DB_PATH", "/data/messages.db")
APP_ENV = os.getenv("APP_ENV", "production")


def get_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                author TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


@app.get("/health")
def health():
    return jsonify(status="ok", env=APP_ENV, db=DB_PATH), 200


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        author = request.form.get("author", "").strip()
        content = request.form.get("content", "").strip()
        if author and content:
            with get_db() as conn:
                conn.execute(
                    "INSERT INTO messages (author, content, created_at) VALUES (?, ?, ?)",
                    (author, content, datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
                )
        return redirect(url_for("index"))

    with get_db() as conn:
        messages = conn.execute(
            "SELECT author, content, created_at FROM messages ORDER BY id DESC"
        ).fetchall()

    return render_template("index.html", messages=messages, env=APP_ENV)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
