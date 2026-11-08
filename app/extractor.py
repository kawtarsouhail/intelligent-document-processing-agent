import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.schemas import Invoice

load_dotenv()  # loads GEMINI_API_KEY and GEMINI_MODEL from .env

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

PROMPT = (
    "You are a document-processing assistant. Read this invoice PDF and "
    "extract the fields. Use dates in YYYY-MM-DD format. Give amounts as "
    "plain numbers without currency symbols. For optional fields that are "
    "not in the document, use null. Never invent values."
)


_client = None


def get_client() -> genai.Client:
    """Create the Gemini client once (on first use) and reuse it."""
    global _client
    if _client is None:
        _client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    return _client


def extract_invoice_from_bytes(pdf_bytes: bytes) -> Invoice:
    response = get_client().models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
            PROMPT,
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Invoice,
            temperature=0,
        ),
    )
    return Invoice.model_validate_json(response.text)


def extract_invoice(pdf_path: str) -> Invoice:
    return extract_invoice_from_bytes(Path(pdf_path).read_bytes())

if __name__ == "__main__":
    try:
        invoice = extract_invoice(sys.argv[1])
        print(invoice.model_dump_json(indent=2))
    except Exception as e:
        print("ERROR TYPE:", type(e).__name__)
        print("ERROR MESSAGE:", str(e)[:800])