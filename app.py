from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)
DB = "notes.db"


def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as c:
        c.execute(
            """CREATE TABLE IF NOT EXISTS notes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )"""
        )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["GET"])
def get_notes():
    with db() as c:
        rows = c.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    text = (data.get("content") or "").strip()
    if not text:
        return jsonify(error="Note is empty"), 400
    with db() as c:
        c.execute("INSERT INTO notes(content) VALUES(?)", (text,))
    return jsonify(ok=True), 201


@app.route("/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):
    data = request.get_json(silent=True) or {}
    text = (data.get("content") or "").strip()
    if not text:
        return jsonify(error="Note is empty"), 400
    with db() as c:
        c.execute("UPDATE notes SET content=? WHERE id=?", (text, note_id))
    return jsonify(ok=True)


@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    with db() as c:
        c.execute("DELETE FROM notes WHERE id=?", (note_id,))
    return jsonify(ok=True)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
