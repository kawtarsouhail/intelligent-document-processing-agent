from datetime import date, datetime

from sqlalchemy import (
    Date, DateTime, ForeignKey, Numeric, String, UniqueConstraint, func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class InvoiceDB(Base):
    __tablename__ = "invoices"
    __table_args__ = (
        UniqueConstraint("supplier_name", "invoice_number", name="uq_supplier_invoice"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    invoice_number: Mapped[str] = mapped_column(String(100))
    invoice_date: Mapped[date] = mapped_column(Date)
    supplier_name: Mapped[str] = mapped_column(String(255))
    client_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    currency: Mapped[str] = mapped_column(String(3))
    total_excl_tax: Mapped[float] = mapped_column(Numeric(12, 2))
    vat_amount: Mapped[float] = mapped_column(Numeric(12, 2))
    total_incl_tax: Mapped[float] = mapped_column(Numeric(12, 2))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    lines: Mapped[list["InvoiceLineDB"]] = relationship(
        back_populates="invoice", cascade="all, delete-orphan"
    )


class InvoiceLineDB(Base):
    __tablename__ = "invoice_lines"

    id: Mapped[int] = mapped_column(primary_key=True)
    invoice_id: Mapped[int] = mapped_column(ForeignKey("invoices.id"))
    description: Mapped[str] = mapped_column(String(500))
    quantity: Mapped[float] = mapped_column(Numeric(12, 3))
    unit_price: Mapped[float] = mapped_column(Numeric(12, 2))

    invoice: Mapped["InvoiceDB"] = relationship(back_populates="lines")
