from flask import Blueprint, request, jsonify, render_template
from app import db, socketio
from app.models.task import Task

task_bp = Blueprint("task", __name__)



@task_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")



@task_bp.route("/tasks", methods=["POST"])
def add_task():
    data = request.json

    try:
        task = Task(
            title=data["title"],
            description=data["description"],
            priority=data["priority"],
            status="Pending",
            user_id=data["user_id"]
        )

        db.session.add(task)
        db.session.commit()

        socketio.emit("update", {"msg": "Task added"})

        return jsonify({"message": "Task added successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500



@task_bp.route("/tasks/<int:user_id>")
def get_tasks(user_id):

    tasks = Task.query.filter_by(user_id=user_id).all()

    return jsonify([
        {
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "status": t.status,
            "priority": t.priority
        }
        for t in tasks
    ])



@task_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    task = Task.query.get(task_id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    data = request.json

    task.status = data.get("status", task.status)

    db.session.commit()

    socketio.emit("update", {"msg": "Task updated"})

    return jsonify({"message": "Updated successfully"})



@task_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    task = Task.query.get(task_id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    socketio.emit("update", {"msg": "Task deleted"})

    return jsonify({"message": "Deleted successfully"})