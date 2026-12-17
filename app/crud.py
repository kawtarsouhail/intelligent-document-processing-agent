from sqlalchemy import func, select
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


def find_invoice(db: Session, supplier_name: str, invoice_number: str) -> InvoiceDB | None:
    """Returns the invoice if this supplier already has this number, else None."""
    query = select(InvoiceDB).where(
        InvoiceDB.supplier_name == supplier_name,
        InvoiceDB.invoice_number == invoice_number,
    )
    return db.scalars(query).first()


def supplier_stats(db: Session, supplier_name: str) -> dict:
    """Number of invoices, average total and maximum total for one supplier."""
    query = select(
        func.count(InvoiceDB.id),
        func.avg(InvoiceDB.total_incl_tax),
        func.max(InvoiceDB.total_incl_tax),
    ).where(InvoiceDB.supplier_name == supplier_name)
    count, average, maximum = db.execute(query).one()
    return {
        "invoice_count": count,
        "average_total": float(average) if average is not None else None,
        "max_total": float(maximum) if maximum is not None else None,
    }