from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

lines = [
    "FACTURE N° F-2026-002",
    "Date : 07/11/2026",
    "Fournisseur : Sahara Emballages SARL",
    "Client : Maroc Logistique SA",
    "",
    "Désignation            Qté     Prix unitaire (MAD)",
    "Palettes bois            20     12.50",
    "Film étirable            10     30.00",
    "",
    "Total HT : 550.00 MAD",
    "TVA 20% : 110.00 MAD",
    "Total TTC : 660.00 MAD",
]

c = canvas.Canvas("sample_docs/invoice_002.pdf", pagesize=A4)
y = 800
for line in lines:
    c.drawString(60, y, line)
    y -= 22
c.save()
print("PDF created")
