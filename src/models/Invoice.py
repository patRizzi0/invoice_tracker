from sqlalchemy import CheckConstraint, Column, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import relationship
from src.database import base


class Invoice(base):
    __tablename__ = "invoice"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'paid', 'overdue')",
            name="check_invoice_status",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(String(255), unique=True, nullable=False)
    date_invoice = Column(Integer, nullable=False)
    date_issued = Column(Integer, nullable=False)
    client_id = Column(Integer, ForeignKey("cliente.id"), nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)
    status = Column(String(20), nullable=False)
    created_at = Column(Integer, nullable=False)

    client = relationship("Client", back_populates="invoices")
