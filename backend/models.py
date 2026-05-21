"""
models.py — SQLAlchemy database models for AI Meeting Assistant
"""

from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import DeclarativeBase
import datetime
import json

class Base(DeclarativeBase):
    pass

class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False, default="Untitled Meeting")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    transcript = Column(Text, nullable=True)
    summary = Column(Text, nullable=True)
    key_points = Column(Text, nullable=True)   # JSON
    action_items = Column(Text, nullable=True)  # JSON
    decisions_taken = Column(Text, nullable=True)  # JSON

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "transcript": self.transcript,
            "summary": self.summary,
            "key_points": json.loads(self.key_points) if self.key_points else [],
            "action_items": json.loads(self.action_items) if self.action_items else [],
            "decisions_taken": json.loads(self.decisions_taken) if self.decisions_taken else [],
        }
