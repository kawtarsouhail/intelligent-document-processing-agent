import pytest
from pydantic import ValidationError
from app.schemas import Invoice, InvoiceLine, TransportNote


def test_valid_invoice():
    invoice = Invoice(
        invoice_number="F-2026-001",
        invoice_date="2026-11-06",
        supplier_name="Atlas Fournitures",
        total_excl_tax=1000,
        vat_amount=200,
        total_incl_tax=1200,
    )
    assert invoice.currency == "MAD"
    assert invoice.invoice_date.year == 2026


def test_invoice_wrong_total():
    with pytest.raises(ValidationError):
        Invoice(
            invoice_number="F-2026-002",
            invoice_date="2026-11-06",
            supplier_name="Atlas Fournitures",
            total_excl_tax=1000,
            vat_amount=200,
            total_incl_tax=999,   # faux !
        )


def test_invoice_missing_field():
    with pytest.raises(ValidationError):
        Invoice(invoice_number="F-003")   # il manque plein de champs


def test_valid_transport_note():
    note = TransportNote(
        note_number="BT-0456",
        note_date="2026-11-05",
        carrier_name="Maroc Transport",
        sender_name="Usine Casablanca",
        recipient_name="Entrepôt Tanger",
        origin="Casablanca",
        destination="Tanger",
        number_of_packages=12,
        weight_kg=340.5,
    )
    assert note.number_of_packages == 12


def test_invoice_line_zero_quantity():
    with pytest.raises(ValidationError):
        InvoiceLine(description="Carton", quantity=0, unit_price=5)
