from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from datetime import datetime
from database import Base


class Todo(Base):
    """Todo model representing a task in the database."""

    __tablename__ = 'todos'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __init__(self, title, description=None, completed=False):
        """Initialize a new Todo instance."""
        self.title = title
        self.description = description
        self.completed = completed

    def __repr__(self):
        """String representation of the Todo object."""
        return f'<Todo {self.id}: {self.title}>'

    def to_dict(self):
        """Convert the Todo object to a dictionary for JSON serialization."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

    @staticmethod
    def validate_title(title):
        """Validate the title field."""
        if not title or not title.strip():
            return False, "Title is required and cannot be empty"
        if len(title) > 200:
            return False, "Title cannot exceed 200 characters"
        return True, None

# Made with Bob
