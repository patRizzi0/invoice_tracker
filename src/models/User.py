from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from src.database import base


class User(base):
    __tablename__ = "utente"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    time_entries = relationship("TimeEntry", back_populates="user")
