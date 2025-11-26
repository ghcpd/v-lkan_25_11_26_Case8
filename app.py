import os
from flask import Flask, jsonify, request

from models import db, Project, Task


app = Flask(__name__)


def init_database(flask_app: Flask) -> None:
    # Try both DATABASE_URL (standard) and DB_URL for compatibility
    database_url = os.environ.get("DATABASE_URL") or os.environ.get("DB_URL")
    if not database_url:
        raise RuntimeError("Missing DATABASE_URL or DB_URL environment variable")

    flask_app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    flask_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(flask_app)

    with flask_app.app_context():
        db.create_all()


init_database(app)


@app.route("/health", methods=["GET"])
def health() -> dict:
    return {"status": "ok"}


@app.route("/projects", methods=["GET"])
def list_projects():
    projects = Project.query.all()
    data = [
        {
            "id": project.id,
            "name": project.name,
            "owner": project.owner,
        }
        for project in projects
    ]
    return jsonify(data)


@app.route("/projects", methods=["POST"])
def create_project():
    payload = request.get_json(force=True)
    name = payload.get("name")
    # Accept both "owner" and "owner_email" for backwards compatibility
    owner = payload.get("owner") or payload.get("owner_email")
    
    if not name:
        return jsonify({"error": "Missing 'name' field"}), 400
    
    if not owner:
        return jsonify({"error": "Missing 'owner' or 'owner_email' field"}), 400

    project = Project(name=name, owner=owner)
    db.session.add(project)
    db.session.commit()

    return jsonify({"id": project.id, "name": project.name, "owner": project.owner}), 201


@app.route("/projects/<int:project_id>/tasks", methods=["GET"])
def list_tasks(project_id: int):
    tasks = db.session.query(Task).filter_by(project_id=project_id).all()
    return jsonify([{"id": task.id, "title": task.title, "status": task.status} for task in tasks])


@app.route("/projects/<int:project_id>/tasks", methods=["POST"])
def create_task(project_id: int):
    """Create a new task for a project."""
    # Verify project exists
    project = Project.query.get(project_id)
    if not project:
        return jsonify({"error": f"Project {project_id} not found"}), 404
    
    payload = request.get_json(force=True)
    title = payload.get("title")
    status = payload.get("status", "todo")
    
    if not title:
        return jsonify({"error": "Missing 'title' field"}), 400
    
    task = Task(title=title, status=status, project_id=project_id)
    db.session.add(task)
    db.session.commit()
    
    return jsonify({"id": task.id, "title": task.title, "status": task.status}), 201


if __name__ == "__main__":
    app.run(debug=True)
