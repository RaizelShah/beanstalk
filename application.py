from flask import Flask, jsonify, render_template, request, redirect, url_for
import os
import sqlite3


DATABASE_PATH = os.path.join(os.path.dirname(__file__), "todo.db")


# Elastic Beanstalk looks for a module-level variable named `application`
application = Flask(__name__)


def get_db_connection():
	conn = sqlite3.connect(DATABASE_PATH)
	conn.row_factory = sqlite3.Row
	return conn


def init_db():
	with sqlite3.connect(DATABASE_PATH) as conn:
		conn.execute(
			"""
			CREATE TABLE IF NOT EXISTS todos (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				title TEXT NOT NULL,
				completed INTEGER NOT NULL DEFAULT 0
			)
			"""
		)
		conn.commit()


@application.route("/", methods=["GET"])
def index():
	conn = get_db_connection()
	cursor = conn.execute("SELECT id, title, completed FROM todos ORDER BY id DESC")
	todos = [dict(id=row["id"], title=row["title"], completed=bool(row["completed"])) for row in cursor.fetchall()]
	conn.close()
	return render_template("index.html", todos=todos)


@application.route("/add", methods=["POST"])
def add_todo():
	title = request.form.get("title", "").strip()
	if title:
		conn = get_db_connection()
		conn.execute("INSERT INTO todos (title) VALUES (?)", (title,))
		conn.commit()
		conn.close()
	return redirect(url_for("index"))


@application.route("/toggle/<int:todo_id>", methods=["POST"])
def toggle_todo(todo_id: int):
	conn = get_db_connection()
	cursor = conn.execute("SELECT completed FROM todos WHERE id = ?", (todo_id,))
	row = cursor.fetchone()
	if row is not None:
		new_val = 0 if row["completed"] else 1
		conn.execute("UPDATE todos SET completed = ? WHERE id = ?", (new_val, todo_id))
		conn.commit()
	conn.close()
	return redirect(url_for("index"))


@application.route("/delete/<int:todo_id>", methods=["POST"])
def delete_todo(todo_id: int):
	conn = get_db_connection()
	conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
	conn.commit()
	conn.close()
	return redirect(url_for("index"))


@application.route("/health")
def health():
	return jsonify(status="ok"), 200


if __name__ == "__main__":
	# Local development server; Elastic Beanstalk will run via WSGI
	init_db()
	application.run(host="0.0.0.0", port=8000, debug=True)


