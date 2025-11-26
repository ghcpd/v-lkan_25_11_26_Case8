import os
from flask import Flask, jsonify, request

from models import db, Project, Task


app = Flask(__name__)


def init_database(flask_app: Flask) -> None:
    # Accept README's DATABASE_URL; fallback to legacy DB_URL
    database_url = os.environ.get("DATABASE_URL") or os.environ.get("DB_URL")
    if not database_url:
        raise RuntimeError("Missing DATABASE_URL environment variable")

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
            "owner_email": project.owner_email,
        }
        for project in projects
    ]
    return jsonify(data)


@app.route("/projects", methods=["POST"])
def create_project():
    payload = request.get_json(force=True)
    name = payload["name"]
    # Support both "owner_email" (README) and legacy "owner"
    owner_email = payload.get("owner_email") or payload.get("owner")
    if not owner_email:
        return jsonify({"error": "Missing 'owner_email'"}), 400

    project = Project(name=name, owner_email=owner_email)
    db.session.add(project)
    db.session.commit()

    return jsonify({"id": project.id, "name": project.name, "owner_email": project.owner_email}), 201


@app.route("/projects/<int:project_id>/tasks", methods=["GET"])
@app.route("/api/projects/<int:project_id>/tasks", methods=["GET"])  # README path
def list_tasks(project_id: int):
    tasks = db.session.query(Task).filter_by(project_id=project_id).all()
    return jsonify([{"id": task.id, "title": task.title, "status": task.status} for task in tasks])


if __name__ == "__main__":
    app.run(debug=True)
