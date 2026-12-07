# Intelligent Document Processing Agent

An AI-powered invoice processing system that automates invoice data extraction, validation, and storage using **Google Gemini, FastAPI, n8n, and PostgreSQL**.

## Overview

The Intelligent Document Processing (IDP) Agent transforms invoice PDFs into structured data through an automated processing pipeline.

It combines Large Language Models (LLMs) with backend validation to extract relevant invoice information, validate the results, and store structured records in a relational database.

The goal is to reduce manual data entry, improve processing efficiency, and provide a foundation for intelligent document automation.

## Architecture

```text
                  Invoice PDF
                       |
                       v
                 n8n Webhook
                       |
                       v
                FastAPI Backend
                       |
                       v
                Google Gemini
                Invoice Extraction
                       |
                       v
               Pydantic Validation
                       |
                       v
                  PostgreSQL
                 Invoice Storage
```

## Features

- **PDF Invoice Processing:** Accepts invoice documents through an n8n webhook.
- **AI-Powered Extraction:** Uses Google Gemini to extract structured information from PDF invoices.
- **Structured Data Validation:** Validates extracted fields using Pydantic schemas.
- **REST API:** Provides FastAPI endpoints for invoice extraction and storage.
- **Database Integration:** Stores validated invoice records in PostgreSQL.
- **Duplicate Detection:** Prevents duplicate invoices based on supplier and invoice number.
- **Workflow Automation:** Uses n8n to orchestrate document processing steps.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| AI / LLM | Google Gemini API |
| Backend | FastAPI |
| Data Validation | Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Workflow Automation | n8n |
| Containerization | Docker |
| Version Control | Git |

## Project Structure

```text
intelligent-document-processing-agent/
│
├── app/
│   ├── main.py
│   ├── extractor.py
│   ├── schemas.py
│   └── ...
│
├── sample_docs/
│   └── ...
│
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/kawtarsouhail/intelligent-document-processing-agent.git
cd intelligent-document-processing-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
DATABASE_URL=your_database_connection_string
```

Replace the placeholders with your own credentials and database configuration.

**Never commit your `.env` file or API keys to GitHub.**

### 5. Start PostgreSQL

```bash
docker compose up -d
```

Check the database container:

```bash
docker compose ps
```

### 6. Start the FastAPI server

```bash
uvicorn app.main:app --reload --host 0.0.0.0
```

The API will be available at:

- API: http://localhost:8000
- Interactive API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## Invoice Processing

The extraction module can also be tested independently:

```bash
python -m app.extractor sample_docs/invoice_002.pdf
```

The system returns structured JSON containing information such as:

```json
{
  "invoice_number": "F-2026-002",
  "invoice_date": "2026-11-07",
  "supplier_name": "Sahara Emballages SARL",
  "client_name": "Maroc Logistique SA",
  "currency": "MAD",
  "total_excl_tax": 550.0,
  "vat_amount": 110.0,
  "total_incl_tax": 660.0
}
```

## Example n8n Workflow

The current workflow consists of three main steps:

1. **Webhook:** Receives an invoice PDF.
2. **Extract Invoice:** Sends the PDF to the FastAPI extraction endpoint.
3. **Save Invoice:** Sends the validated invoice data to the database through the API.

This approach separates workflow orchestration from document extraction and backend business logic.

## Future Improvements

- Email-based invoice intake using IMAP or Gmail.
- Support for multiple PDF attachments.
- Human-in-the-loop validation and approval through Telegram.
- Automated email notifications.
- Improved error handling and processing logs.
- Deployment and CI/CD automation.

## Author

**Kawtar Souhail**

Master's graduate in Intelligent Systems Engineering, interested in Data Engineering, Artificial Intelligence, and intelligent automation.

- GitHub: https://github.com/kawtarsouhail
- Portfolio: https://kawtar-portfolio-ten.vercel.app

---

*This project is developed as a practical implementation of AI-powered document processing and workflow automation.*
