from datetime import date
from pydantic import BaseModel, Field, field_validator, model_validator


class InvoiceLine(BaseModel):
    """Une ligne de facture."""
    description: str
    quantity: float
    unit_price: float = Field(ge=0)    # ge = greater or equal : supporté par Gemini

    @field_validator("quantity")
    @classmethod
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("quantity must be greater than 0")
        return v


class Invoice(BaseModel):
    """Une facture fournisseur."""
    invoice_number: str = Field(min_length=1)
    invoice_date: date
    supplier_name: str
    client_name: str | None = None
    currency: str = Field(default="MAD", min_length=3, max_length=3)
    total_excl_tax: float = Field(ge=0)   # total HT
    vat_amount: float = Field(ge=0)       # montant TVA
    total_incl_tax: float = Field(ge=0)   # total TTC
    lines: list[InvoiceLine] = []

    @model_validator(mode="after")
    def check_totals(self):
        """Vérifie que HT + TVA = TTC (tolérance d'1 centime)."""
        expected = self.total_excl_tax + self.vat_amount
        if abs(expected - self.total_incl_tax) > 0.01:
            raise ValueError(
                f"Total incohérent : HT + TVA = {expected}, mais TTC = {self.total_incl_tax}"
            )
        return self


class TransportNote(BaseModel):
    """Un bon de transport."""
    note_number: str = Field(min_length=1)
    note_date: date
    carrier_name: str                  # transporteur
    sender_name: str                   # expéditeur
    recipient_name: str                # destinataire
    origin: str
    destination: str
    number_of_packages: int = Field(ge=1)   # entier : >= 1 équivaut à > 0
    weight_kg: float | None = None

    @field_validator("weight_kg")
    @classmethod
    def weight_must_be_positive(cls, v):
        if v is not None and v <= 0:
            raise ValueError("weight_kg must be greater than 0")
        return v