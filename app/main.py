import logging

from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.extractor import extract_invoice_from_bytes
from app.schemas import Invoice

logger = logging.getLogger("uvicorn.error")

app = FastAPI(
    title="IDP Agent",
    description="Extracts and validates data from invoices and transport notes.",
    version="0.3.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/validate/invoice")
def validate_invoice(invoice: Invoice):
    return {"status": "valid", "data": invoice}


@app.post("/extract/invoice")
def extract_invoice_endpoint(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are accepted.")

    pdf_bytes = file.file.read()

    try:
        invoice = extract_invoice_from_bytes(pdf_bytes)
    except ValidationError as e:
        raise HTTPException(
            status_code=422,
            detail=e.errors(include_url=False, include_context=False),
        )
    except Exception as e:
        logger.exception("LLM call failed")
        raise HTTPException(
            status_code=502, detail=f"LLM call failed: {type(e).__name__}"
        )

    return {"status": "valid", "data": invoice}


@app.post("/invoices", status_code=201)
def create_invoice(invoice: Invoice, db: Session = Depends(get_db)):
    try:
        row = crud.save_invoice(db, invoice)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="This invoice already exists (same supplier and invoice number).",
        )
    return {"status": "saved", "id": row.id}


@app.get("/invoices")
def get_invoices(db: Session = Depends(get_db)):
    rows = crud.list_invoices(db)
    return [Invoice.model_validate(row, from_attributes=True) for row in rows]


# ---- Tools for the AI agent (called from n8n) ----


@app.get("/tools/check-duplicate")
def check_duplicate(supplier: str, invoice_number: str, db: Session = Depends(get_db)):
    return {"duplicate": crud.find_invoice(db, supplier, invoice_number) is not None}


@app.get("/tools/supplier-history")
def supplier_history(supplier: str, db: Session = Depends(get_db)):
    return {"supplier": supplier, **crud.supplier_stats(db, supplier)}