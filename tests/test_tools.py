import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import models  # noqa: F401  (registers the tables)
from app.database import Base, get_db
from app.main import app

INVOICE = {
    "invoice_number": "F-1",
    "invoice_date": "2026-11-06",
    "supplier_name": "Atlas Fournitures",
    "total_excl_tax": 1000,
    "vat_amount": 200,
    "total_incl_tax": 1200,
}


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine, autoflush=False)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_check_duplicate(client):
    params = {"supplier": "Atlas Fournitures", "invoice_number": "F-1"}
    assert client.get("/tools/check-duplicate", params=params).json() == {"duplicate": False}
    client.post("/invoices", json=INVOICE)
    assert client.get("/tools/check-duplicate", params=params).json() == {"duplicate": True}


def test_supplier_history(client):
    client.post("/invoices", json=INVOICE)
    data = client.get("/tools/supplier-history", params={"supplier": "Atlas Fournitures"}).json()
    assert data["invoice_count"] == 1
    assert data["max_total"] == 1200.0


def test_supplier_history_unknown_supplier(client):
    data = client.get("/tools/supplier-history", params={"supplier": "Nobody"}).json()
    assert data["invoice_count"] == 0
    assert data["average_total"] is None
