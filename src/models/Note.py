from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from src.database import base


class Note(base):
    __tablename__ = "nota"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String(255), nullable=False)
    project_id = Column(Integer, ForeignKey("progetto.id"), nullable=False)
    timestamp = Column(DateTime, nullable=False)

    time_entry_id = Column(Integer, ForeignKey("time_entry.id"), nullable=False)
    project = relationship("Project", back_populates="notes")
    time_entry = relationship("TimeEntry", back_populates="notes")
