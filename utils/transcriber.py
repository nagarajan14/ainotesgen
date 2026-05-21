"""
transcriber.py — Speech-to-Text module for AI Meeting Assistant
Converts meeting audio files to text using:
  1. OpenAI Whisper API (cloud, primary)
  2. Local HuggingFace Whisper model (offline fallback)

Requires: FFmpeg for audio format conversion
"""

import os
import warnings
import shutil
import platform

from dotenv import load_dotenv

warnings.filterwarnings("ignore")
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# ──────────────────────────────────────
# FFmpeg Checks
# ──────────────────────────────────────

def check_ffmpeg():
    """Verify FFmpeg is installed and accessible."""
    if shutil.which("ffmpeg"):
        return True

    # Check common macOS Homebrew paths
    for path in ["/opt/homebrew/bin", "/usr/local/bin"]:
        ffmpeg_path = os.path.join(path, "ffmpeg")
        if os.path.exists(ffmpeg_path):
            os.environ["PATH"] += os.pathsep + path
            return True

    return False


def get_ffmpeg_install_hint():
    """Return OS-specific FFmpeg installation instructions."""
    system = platform.system().lower()
    if "darwin" in system:
        return "brew install ffmpeg"
    elif "linux" in system:
        return "sudo apt install ffmpeg"
    return "Download FFmpeg from https://ffmpeg.org/download.html"


# ──────────────────────────────────────
# Transcription (Placeholder)
# ──────────────────────────────────────

def transcribe_audio(filepath):
    """
    Transcribe an audio file to text.

    Pipeline:
      1. Try OpenAI Whisper API (if API key configured)
      2. Fall back to local HuggingFace Whisper model
      3. Return friendly error if both fail

    Args:
        filepath: Path to the audio file (.mp3, .wav, .m4a, etc.)

    Returns:
        dict with keys: text, segments, language
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Audio file not found: {filepath}")

    if os.path.getsize(filepath) == 0:
        return {
            "text": "The audio file appears to be empty or silent.",
            "segments": [],
            "language": "en"
        }

    # TODO: Implement OpenAI Whisper API transcription
    # TODO: Implement local HuggingFace Whisper fallback
    # TODO: Implement FFmpeg audio conversion pipeline

    return {
        "text": "[Transcription pending — Whisper integration not yet implemented]",
        "segments": [],
        "language": "en"
    }
