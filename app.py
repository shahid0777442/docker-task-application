import os
import sqlite3
from contextlib import closing

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_PATH = os.environ.get("DB_PATH", os.path.join(app.root_path, "data", "tasks.db"))


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def query(sql, args=()):
    """Run one statement and return (rows, last_id, changed_count)."""
    with closing(connect()) as conn, conn:
        cur = conn.execute(sql, args)
        return [dict(r) for r in cur.fetchall()], cur.lastrowid, cur.rowcount


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    query(
        "CREATE TABLE IF NOT EXISTS tasks ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "title TEXT NOT NULL,"
        "done INTEGER NOT NULL DEFAULT 0)"
    )


init_db()


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/api/tasks")
def list_tasks():
    rows, _, _ = query("SELECT id, title, done FROM tasks ORDER BY id DESC")
    return jsonify(rows)


@app.post("/api/tasks")
def add_task():
    data = request.get_json(silent=True)
    title = data.get("title") if isinstance(data, dict) else None
    if not isinstance(title, str) or not title.strip() or len(title.strip()) > 200:
        return jsonify(error="title must be 1-200 characters"), 400
    title = title.strip()
    _, new_id, _ = query("INSERT INTO tasks (title) VALUES (?)", (title,))
    return jsonify(id=new_id, title=title, done=0), 201


@app.patch("/api/tasks/<int:task_id>")
def toggle_task(task_id):
    _, _, changed = query("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    if not changed:
        return jsonify(error="not found"), 404
    return "", 204


@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    _, _, changed = query("DELETE FROM tasks WHERE id = ?", (task_id,))
    if not changed:
        return jsonify(error="not found"), 404
    return "", 204


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)))
