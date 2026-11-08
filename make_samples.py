from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

lines = [
    "FACTURE N° F-2026-001",
    "Date : 06/11/2026",
    "Fournisseur : Atlas Fournitures SARL",
    "Client : Maroc Logistique SA",
    "",
    "Désignation            Qté     Prix unitaire (MAD)",
    "Cartons d'emballage     100     5.00",
    "Ruban adhésif            50     8.00",
    "",
    "Total HT : 900.00 MAD",
    "TVA 20% : 180.00 MAD",
    "Total TTC : 1080.00 MAD",
]

c = canvas.Canvas("sample_docs/invoice_001.pdf", pagesize=A4)
y = 800
for line in lines:
    c.drawString(60, y, line)
    y -= 22
c.save()
print("PDF created")
