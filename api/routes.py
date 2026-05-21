"""
routes.py — REST API endpoint definitions for AI Meeting Assistant
Handles audio upload, transcription, AI analysis, and meeting history.
"""

import os
import uuid
from pathlib import Path
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

from backend.config import Config

api_bp = Blueprint("api", __name__, url_prefix="/api")


def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS


def error_response(message, code=400, diagnostics=None):
    """Standard error response format."""
    res = {"error": message}
    if diagnostics:
        res["diagnostics"] = diagnostics
    return jsonify(res), code


# ──────────────────────────────────────
# Health Check
# ──────────────────────────────────────
@api_bp.route("/health", methods=["GET"])
def health():
    """Returns system health status and dependency diagnostics."""
    return jsonify({
        "status": "ok",
        "version": "1.0.0",
        "message": "AI Meeting Assistant is running."
    })


# ──────────────────────────────────────
# Audio Transcription
# ──────────────────────────────────────
@api_bp.route("/transcribe", methods=["POST"])
def transcribe():
    """Upload an audio file and receive a text transcript."""
    if "audio" not in request.files:
        return error_response("No audio file provided.")

    file = request.files["audio"]
    if file.filename == "":
        return error_response("No file selected.")
    if not allowed_file(file.filename):
        return error_response(
            f"Unsupported file type. Allowed: {', '.join(Config.ALLOWED_EXTENSIONS)}"
        )

    # Save uploaded file
    Config.UPLOAD_FOLDER.mkdir(exist_ok=True)
    safe_name = secure_filename(file.filename)
    filepath = Config.UPLOAD_FOLDER / f"{uuid.uuid4().hex}_{safe_name}"

    try:
        file.save(str(filepath))

        if filepath.stat().st_size == 0:
            return error_response("The uploaded audio file is empty (0 bytes).")

        # TODO: Integrate transcriber.transcribe_audio(filepath)
        return jsonify({
            "success": True,
            "transcript": "[Transcription will appear here — Whisper integration pending]",
            "language": "en"
        })
    except Exception as exc:
        return error_response(f"Transcription failed: {str(exc)}", 500)
    finally:
        try:
            if filepath.exists():
                filepath.unlink()
        except Exception:
            pass


# ──────────────────────────────────────
# AI Analysis
# ──────────────────────────────────────
@api_bp.route("/analyze", methods=["POST"])
def analyze():
    """Analyze a transcript and extract summary, key points, action items."""
    data = request.get_json(silent=True)
    if not data:
        return error_response("Request body must be JSON.")

    transcript = data.get("transcript", "").strip()
    title = data.get("title", "Untitled Meeting").strip() or "Untitled Meeting"

    if not transcript:
        return error_response("'transcript' field is required and cannot be empty.")

    try:
        # TODO: Integrate summarizer.analyze_transcript(transcript)
        return jsonify({
            "success": True,
            "meeting_id": None,
            "summary": "[AI summary will appear here — LLM integration pending]",
            "key_points": ["[Key points extraction pending]"],
            "action_items": [
                {"task": "[Action items pending]", "assignee": "TBD", "deadline": "TBD"}
            ],
            "decisions_taken": ["[Decisions extraction pending]"]
        })
    except Exception as exc:
        return error_response(f"AI analysis failed: {str(exc)}", 500)


# ──────────────────────────────────────
# Meeting History
# ──────────────────────────────────────
@api_bp.route("/history", methods=["GET"])
def history():
    """Retrieve all saved meetings."""
    try:
        from backend.database import get_meetings
        return jsonify({"success": True, "meetings": get_meetings()})
    except Exception as e:
        return error_response(f"Failed to fetch history: {str(e)}", 500)


@api_bp.route("/history/<int:meeting_id>", methods=["GET"])
def get_meeting(meeting_id):
    """Retrieve a single meeting by ID."""
    try:
        from backend.database import get_meeting_by_id
        meeting = get_meeting_by_id(meeting_id)
        if not meeting:
            return error_response(f"Meeting {meeting_id} not found.", 404)
        return jsonify({"success": True, "meeting": meeting})
    except Exception as e:
        return error_response(f"Database query failed: {str(e)}", 500)


@api_bp.route("/history/<int:meeting_id>", methods=["DELETE"])
def remove_meeting(meeting_id):
    """Delete a meeting by ID."""
    try:
        from backend.database import delete_meeting
        deleted = delete_meeting(meeting_id)
        if not deleted:
            return error_response(f"Meeting {meeting_id} not found.", 404)
        return jsonify({"success": True, "message": f"Meeting {meeting_id} deleted."})
    except Exception as e:
        return error_response(f"Failed to delete meeting: {str(e)}", 500)
