from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import ValidationError

from app.extractor import extract_invoice_from_bytes
from app.schemas import Invoice
import logging

logger = logging.getLogger("uvicorn.error")

app = FastAPI(
    title="IDP Agent",
    description="Extracts and validates data from invoices and transport notes.",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/validate/invoice")
def validate_invoice(invoice: Invoice):
    # FastAPI already validated the JSON body with your Pydantic rules.
    # If it was invalid, it answered 422 before reaching this line.
    return {"status": "valid", "data": invoice}


@app.post("/extract/invoice")
def extract_invoice_endpoint(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are accepted.")

    pdf_bytes = file.file.read()

    try:
        invoice = extract_invoice_from_bytes(pdf_bytes)
    except ValidationError as e:
        # The LLM answered, but its answer broke our rules
        raise HTTPException(
            status_code=422,
            detail=e.errors(include_url=False, include_context=False),
        )
    except Exception as e:
        # The LLM call itself failed (quota, network, model...)
        raise HTTPException(
            status_code=502, detail=f"LLM call failed: {type(e).__name__}"
        )

    return {"status": "valid", "data": invoice}
