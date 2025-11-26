import os
from flask import Flask, jsonify, request, Blueprint

from models import db, Project, Task


def init_database(flask_app: Flask) -> None:
    """Initialize the DB from environment variable DB_URL.

    This is separated into a function so tests can create an app with
    a test database (e.g. sqlite:///:memory:).
    """
    database_url = os.environ.get("DB_URL")
    if not database_url:
        raise RuntimeError("Missing DB_URL environment variable")

    flask_app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    flask_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(flask_app)

    with flask_app.app_context():
        db.create_all()


bp = Blueprint("main", __name__)


@bp.route("/health", methods=["GET"])
def health() -> dict:
    return {"status": "ok"}


@bp.route("/projects", methods=["GET"])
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


@bp.route("/projects", methods=["POST"])
def create_project():
    payload = request.get_json(force=True)
    name = payload.get("name")
    # Accept both owner and owner_email from tutorials for backwards compatibility
    owner = payload.get("owner") or payload.get("owner_email")

    if not name or not owner:
        return jsonify({"error": "name and owner are required"}), 400

    project = Project(name=name, owner=owner)
    db.session.add(project)
    db.session.commit()

    return jsonify({"id": project.id, "name": project.name, "owner": project.owner}), 201


@bp.route("/projects/<int:project_id>/tasks", methods=["GET"])
def list_tasks(project_id: int):
    tasks = db.session.query(Task).filter_by(project_id=project_id).all()
    return jsonify([{"id": task.id, "title": task.title, "status": task.status} for task in tasks])


@bp.route("/projects/<int:project_id>/tasks", methods=["POST"])
def create_task(project_id: int):
    payload = request.get_json(force=True)
    title = payload.get("title")
    status = payload.get("status") or "todo"

    if not title:
        return jsonify({"error": "title is required"}), 400

    if not Project.query.filter_by(id=project_id).first():
        return jsonify({"error": "project not found"}), 404

    task = Task(title=title, status=status, project_id=project_id)
    db.session.add(task)
    db.session.commit()

    return jsonify({"id": task.id, "title": task.title, "status": task.status}), 201


def create_app(config: dict | None = None) -> Flask:
    """Application factory used in tests and for running the app.

    If `config` is provided it will be applied on the Flask instance.
    When used from the command line, callers should set the DB_URL env var
    and call init_database(app) explicitly or use the factory without a
    custom config (see __main__ below).
    """
    app = Flask(__name__)

    if config:
        app.config.update(config)

    # register app routes (blueprint must already have been configured)
    app.register_blueprint(bp)

    # Initialize SQLAlchemy when there is a DB_URL available in env or
    # when a config with SQLALCHEMY_DATABASE_URI was provided.
    if app.config.get("SQLALCHEMY_DATABASE_URI"):
        db.init_app(app)
        with app.app_context():
            db.create_all()

    return app


# Create a default global app only when used as a module for simple runs.
try:
    # Only initialize default app if environment variable is present.
    if os.environ.get("DB_URL"):
        app = create_app()
    else:
        app = create_app({})
except Exception:
    # In environments without DB_URL we still want imports to succeed so
    # keep a minimal app instance (initialization deferred).
    app = Flask(__name__)
