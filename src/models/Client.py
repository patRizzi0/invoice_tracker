from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from src.database import base


class Client(base):
    __tablename__ = "cliente"

    id = Column(Integer, primary_key=True, index=True)
    associated_company = Column(String(255), nullable=False)
    telephone = Column(String(20), nullable=False)
    email = Column(String(255), nullable=False)

    projects = relationship("Project", back_populates="client")
    invoices = relationship("Invoice", back_populates="client")
