from fastapi import FastAPI, UploadFile, File
import os
import pdfplumber
from app.analyzer import analyze_earnings_call


app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def health_check():
    return {"status": "Research tool API is running"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    extracted_text = extract_text(file_path)

    if not extracted_text.strip():
        return {
            "error": "Text extraction failed. Document may be scanned (OCR not enabled)."
        }

    analysis_result = analyze_earnings_call(extracted_text)

    return {
        "filename": file.filename,
        "analysis": analysis_result
    }

def extract_text(file_path):
    text = ""

    if file_path.endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    return text
