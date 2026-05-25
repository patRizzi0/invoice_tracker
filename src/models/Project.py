from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from src.database import base

class Project(base):
    __tablename__ = "progetto"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(String(255), nullable=True)
    date_created = Column(DateTime, nullable=False)
    date_due = Column(DateTime, nullable=True)
    client_id = Column(Integer, ForeignKey("cliente.id"), nullable=False)

    client = relationship("Client", back_populates="projects")
    time_entries = relationship("TimeEntry", back_populates="project")
    notes = relationship("Note", back_populates="project")

