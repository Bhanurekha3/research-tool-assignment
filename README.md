# Internal Research Tool – Earnings Call Analyzer

## Overview

This project implements a minimal internal research portal that ingests unstructured documents (PDF/TXT) and produces structured, analyst-ready outputs.

The focus is on structured research tooling rather than open-ended chatbot interaction.

---

## End-to-End Flow

1. Document upload via API
2. Raw document storage
3. Text extraction from document
4. Research tool execution
5. Structured analyst output returned

---

## Research Tool Implemented

Option B: Earnings Call / Management Commentary Summary

The tool extracts structured insights including:

- Management tone
- Confidence level
- Key positives (with supporting quotes)
- Key concerns (with supporting quotes)
- Forward guidance (revenue, margin, capex)
- Capacity utilization
- Growth initiatives

---

## Judgment Calls

### Management Tone
Derived deterministically using keyword signals in the demo version.

### Handling Missing Information
If information is not present in the document, the system explicitly returns:
"Not mentioned in document"

### Hallucination Control
- Structured output schema enforced
- No free-form responses
- Missing data never inferred
- Deterministic research tool behavior

---

## Architecture Design

- API layer separated from research logic
- Analyzer module isolated for extensibility
- LLM-ready architecture (toggle-based design)
- Easily switchable to real LLM integration

---

## LLM Integration Note

The research tool is architected for LLM usage.

For this assignment demo, the LLM layer is deterministic and does not call external APIs. The architecture supports real LLM integration by enabling the toggle in `analyzer.py`.

---

## Limitations

- OCR for scanned PDFs is not implemented
- Large documents may require chunking
- Free hosting may impose file size limits

---

## Deployment

Deployed via Render.

Swagger API available at:
`/docs`
