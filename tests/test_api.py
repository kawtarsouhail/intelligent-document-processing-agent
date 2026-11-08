from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

VALID_INVOICE = {
    "invoice_number": "F-2026-001",
    "invoice_date": "2026-11-06",
    "supplier_name": "Atlas Fournitures",
    "total_excl_tax": 1000,
    "vat_amount": 200,
    "total_incl_tax": 1200,
}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_validate_valid_invoice():
    response = client.post("/validate/invoice", json=VALID_INVOICE)
    assert response.status_code == 200
    assert response.json()["status"] == "valid"


def test_validate_wrong_total():
    bad = {**VALID_INVOICE, "total_incl_tax": 999}
    response = client.post("/validate/invoice", json=bad)
    assert response.status_code == 422


def test_extract_rejects_non_pdf():
    response = client.post(
        "/extract/invoice",
        files={"file": ("note.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 400
