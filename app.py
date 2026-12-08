
from flask import Flask, request, jsonify
import sqlite3
from contextlib import contextmanager
from prometheus_flask_exporter import PrometheusMetrics
from flasgger import Swagger

app = Flask(__name__)
Swagger(app)
metrics = PrometheusMetrics(app)
DB_NAME = "tasks.db"


@contextmanager
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0
            )
        """)


@app.route("/health", methods=["GET"])
def health():
    """
    Check whether the Flask API is healthy.
    ---
    tags:
      - Health
    responses:
      200:
        description: API is healthy
        examples:
          application/json:
            status: healthy
    """
    return jsonify({"status": "healthy"}), 200



@app.route("/tasks", methods=["GET"])
def get_tasks():
    """
    Retrieve all tasks.
    ---
    tags:
      - Tasks
    responses:
      200:
        description: List of tasks retrieved successfully
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              title:
                type: string
                example: Complete DevOps project
              completed:
                type: boolean
                example: false
    """
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, title, completed FROM tasks ORDER BY id"
        ).fetchall()

    result = [
        {
            "id": row["id"],
            "title": row["title"],
            "completed": bool(row["completed"])
        }
        for row in rows
    ]

    return jsonify(result), 200



@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):

    """
    Retrieve a task by its ID.
    ---
    tags:
      - Tasks
    parameters:
      - name: task_id
        in: path
        type: integer
        required: true
        description: ID of the task to retrieve
    responses:
      200:
        description: Task retrieved successfully
      404:
        description: Task not found
        schema:
          type: object
          properties:
            error:
              type: string
              example: Task not found
    """

    with get_db() as conn:
        row = conn.execute(
            "SELECT id, title, completed FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

    if row is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({
        "id": row["id"],
        "title": row["title"],
        "completed": bool(row["completed"])
    }), 200


@app.route("/tasks", methods=["POST"])
def create_task():

    """
    Create a new task.
    ---
    tags:
      - Tasks
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - title
          properties:
            title:
              type: string
              example: Learn Kubernetes
    responses:
      201:
        description: Task created successfully
      400:
        description: Invalid request or missing title
        schema:
          type: object
          properties:
            error:
              type: string
              example: A non-empty title is required
    """

    data = request.get_json(silent=True)

    if (
        not isinstance(data, dict)
        or not isinstance(data.get("title"), str)
        or not data["title"].strip()
    ):
        return jsonify({
            "error": "A non-empty title is required"
        }), 400

    title = data["title"].strip()

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title,)
        )
        task_id = cursor.lastrowid

    return jsonify({
        "id": task_id,
        "title": title,
        "completed": False
    }), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    """
    Update an existing task.
    ---
    tags:
      - Tasks
    consumes:
      - application/json
    parameters:
      - name: task_id
        in: path
        type: integer
        required: true
        description: ID of the task to update
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            title:
              type: string
              example: Learn Docker
            completed:
              type: boolean
              example: true
    responses:
      200:
        description: Task updated successfully
      400:
        description: Invalid request or no fields to update
      404:
        description: Task not found
    """

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({"error": "A JSON object is required"}), 400

    if "title" not in data and "completed" not in data:
        return jsonify({"error": "No fields to update"}), 400

    if "title" in data and (
        not isinstance(data["title"], str)
        or not data["title"].strip()
    ):
        return jsonify({"error": "Title cannot be empty"}), 400

    if "completed" in data and not isinstance(data["completed"], bool):
        return jsonify({
            "error": "completed must be a boolean"
        }), 400

    with get_db() as conn:
        row = conn.execute(
            "SELECT id, title, completed FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        if row is None:
            return jsonify({"error": "Task not found"}), 404

        title = data.get("title", row["title"])
        if "title" in data:
            title = title.strip()

        completed = data.get("completed", bool(row["completed"]))

        conn.execute(
            "UPDATE tasks SET title = ?, completed = ? WHERE id = ?",
            (title, int(completed), task_id)
        )

    return jsonify({
        "id": task_id,
        "title": title,
        "completed": completed
    }), 200


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    """
    Delete a task by its ID.
    ---
    tags:
      - Tasks
    parameters:
      - name: task_id
        in: path
        type: integer
        required: true
        description: ID of the task to delete
    responses:
      200:
        description: Task deleted successfully
        schema:
          type: object
          properties:
            message:
              type: string
              example: Task deleted
      404:
        description: Task not found
        schema:
          type: object
          properties:
            error:
              type: string
              example: Task not found
    """

    with get_db() as conn:
        cursor = conn.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        if cursor.rowcount == 0:
            return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
