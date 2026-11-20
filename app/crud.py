from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import InvoiceDB, InvoiceLineDB
from app.schemas import Invoice


def save_invoice(db: Session, invoice: Invoice) -> InvoiceDB:
    row = InvoiceDB(
        **invoice.model_dump(exclude={"lines"}),
        lines=[InvoiceLineDB(**line.model_dump()) for line in invoice.lines],
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_invoices(db: Session, limit: int = 50) -> list[InvoiceDB]:
    query = select(InvoiceDB).order_by(InvoiceDB.id.desc()).limit(limit)
    return list(db.scalars(query).all())
