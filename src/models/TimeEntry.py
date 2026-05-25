from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from src.database import base


class TimeEntry(base):
    __tablename__ = "time_entry"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("progetto.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("utente.id"), nullable=False)
    date = Column(DateTime, nullable=False)
    hours = Column(Integer, nullable=False)
    description = Column(String(255), nullable=True)

    project = relationship("Project", back_populates="time_entries")
    user = relationship("User", back_populates="time_entries")
    # In Invoice
    time_entries = relationship("TimeEntry", back_populates="invoice")

    # In TimeEntry
    invoice_id = Column(Integer, ForeignKey("invoice.id"), nullable=True)
    invoice = relationship("Invoice", back_populates="time_entries")
