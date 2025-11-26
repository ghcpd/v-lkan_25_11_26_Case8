import os
from flask import Flask, jsonify, request

from models import db, Project, Task


app = Flask(__name__)


def init_database(flask_app: Flask) -> None:
    # Accept either DB_URL (preferred) or DATABASE_URL for compatibility with different environments
    database_url = os.environ.get("DB_URL") or os.environ.get("DATABASE_URL")
    if not database_url:
        raise RuntimeError("Missing DB_URL or DATABASE_URL environment variable")

    flask_app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    flask_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(flask_app)

    with flask_app.app_context():
        db.create_all()


init_database(app)

# --- Compatibility routes to support /api/ prefix used by docs ---

@app.route("/api/projects", methods=["GET"])  # alias for /projects
def list_projects_api():
    return list_projects()


@app.route("/api/projects", methods=["POST"])  # alias for /projects
def create_project_api():
    return create_project()


@app.route("/api/projects/<int:project_id>/tasks", methods=["GET"])  # alias for /projects/<id>/tasks
def list_tasks_api(project_id: int):
    return list_tasks(project_id)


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
    name = payload["name"]
    owner = payload["owner"]

    project = Project(name=name, owner=owner)
    db.session.add(project)
    db.session.commit()

    return jsonify({"id": project.id, "name": project.name, "owner": project.owner}), 201


@app.route("/projects/<int:project_id>/tasks", methods=["GET"])
def list_tasks(project_id: int):
    tasks = db.session.query(Task).filter_by(project_id=project_id).all()
    return jsonify([{"id": task.id, "title": task.title, "status": task.status} for task in tasks])
