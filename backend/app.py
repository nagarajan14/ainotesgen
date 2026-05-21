"""
app.py — Flask application entry point for AI Meeting Assistant
"""

import sys
from pathlib import Path

# Ensure project root is on sys.path for clean imports
PROJECT_ROOT = Path(__file__).parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from flask import Flask, render_template
from backend.config import Config
from backend.database import init_db
from api.routes import api_bp


def create_app():
    """Application factory — creates and configures the Flask app."""
    app = Flask(
        __name__,
        template_folder=str(PROJECT_ROOT / "templates"),
        static_folder=str(PROJECT_ROOT / "static"),
    )

    app.config["SECRET_KEY"] = Config.SECRET_KEY
    app.config["MAX_CONTENT_LENGTH"] = Config.MAX_UPLOAD_SIZE_MB * 1024 * 1024

    # Ensure upload directory exists
    Config.UPLOAD_FOLDER.mkdir(exist_ok=True)

    # Initialize database
    init_db()

    # Register API blueprint
    app.register_blueprint(api_bp)

    # --- Page Routes ---
    @app.route("/")
    def index():
        return render_template("index.html")

    return app


# --- Entry Point ---
if __name__ == "__main__":
    app = create_app()
    print(f"\n🎙️  AI Meeting Assistant running at http://127.0.0.1:{Config.FLASK_PORT}\n")
    app.run(
        host=Config.FLASK_HOST,
        port=Config.FLASK_PORT,
        debug=Config.FLASK_DEBUG,
    )
