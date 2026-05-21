"""
summarizer.py — LLM-powered meeting analysis for AI Meeting Assistant
Analyzes meeting transcripts to extract:
  - Executive summary
  - Key discussion points
  - Action items (task, assignee, deadline)
  - Decisions taken

Uses:
  1. OpenAI GPT-4o-mini (cloud, primary)
  2. Ollama Llama3 (local, fallback)
  3. Rule-based heuristic NLP (offline, safety net)
"""

import os
import json
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

# System prompt for AI analysis
SYSTEM_PROMPT = """You are an expert meeting analyst. You strictly output raw valid JSON.

Given the meeting transcript, extract:
1. "summary": A concise executive summary.
2. "key_points": Array of strings of the most important discussion points.
3. "action_items": Array of objects with "task", "assignee", and "deadline".
4. "decisions_taken": Array of strings of key decisions.

Respond ONLY with this JSON format:
{
  "summary": "...",
  "key_points": ["...", "..."],
  "action_items": [{"task": "...", "assignee": "...", "deadline": "..."}],
  "decisions_taken": ["...", "..."]
}"""


# ──────────────────────────────────────
# Ollama Diagnostics
# ──────────────────────────────────────

def diagnose_ollama():
    """Check Ollama installation status, connectivity, and available models."""
    # TODO: Implement Ollama health check
    return {
        "installed": False,
        "running": False,
        "model_exists": False,
        "available_models": [],
        "suggestions": ["Ollama diagnostics not yet implemented."]
    }


# ──────────────────────────────────────
# Transcript Analysis (Placeholder)
# ──────────────────────────────────────

def analyze_transcript(transcript):
    """
    Analyze a meeting transcript using AI.

    Pipeline:
      1. Try OpenAI GPT-4o-mini (if API key configured)
      2. Fall back to local Ollama Llama3
      3. Fall back to offline rule-based heuristic engine

    Args:
        transcript: The full meeting transcript text.

    Returns:
        dict with keys: summary, key_points, action_items, decisions_taken
    """
    if not transcript or not transcript.strip():
        raise ValueError("Transcript is empty — nothing to analyse.")

    # TODO: Implement OpenAI GPT analysis
    # TODO: Implement Ollama Llama3 fallback
    # TODO: Implement offline heuristic NLP fallback

    return {
        "summary": "[AI summary pending — LLM integration not yet implemented]",
        "key_points": ["[Key points extraction pending]"],
        "action_items": [
            {"task": "[Action items pending]", "assignee": "TBD", "deadline": "TBD"}
        ],
        "decisions_taken": ["[Decisions extraction pending]"]
    }
