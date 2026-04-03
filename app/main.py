from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.security import APIKeyHeader
from dotenv import load_dotenv
import os

from extractors.pdf_extractor import extract_text_from_pdf
from extractors.docx_extractor import extract_text_from_docx
from extractors.image_extractor import extract_text_from_image
from ai.llm_processor import analyze_text_with_llm

# Load .env file
load_dotenv()
API_KEY = os.getenv("API_KEY")

# Create FastAPI app
app = FastAPI(title="AI Document Analysis API")

# 🔐 Swagger API Key Security
api_key_header = APIKeyHeader(name="authorization", auto_error=False)

def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

# Home route
@app.get("/")
def home():
    return {"message": "API is running"}

# Analyze document route
@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    api_key: str = Depends(verify_api_key)
):
    file_bytes = await file.read()
    filename = file.filename.lower()

    # Detect file type and extract text
    if filename.endswith(".pdf"):
        text = extract_text_from_pdf(file_bytes)

    elif filename.endswith(".docx"):
        text = extract_text_from_docx(file_bytes)

    elif filename.endswith((".png", ".jpg", ".jpeg")):
        text = extract_text_from_image(file_bytes)

    else:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    # If no text found
    if not text.strip():
        raise HTTPException(status_code=400, detail="No text found")

    # Send text to LLM
    ai_result = analyze_text_with_llm(text)

    # Return response
    return {
        "filename": filename,
        "extracted_text_length": len(text),
        "analysis": ai_result
    }