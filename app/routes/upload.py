from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil
import json
from app.services.pdf_parser import extract_text_from_pdf
from app.services.preprocess import split_into_chunks
from app.services.indexer import build_inverted_index

router = APIRouter()

UPLOAD_DIR = "app/storage/uploads"
INDEX_FILE = "app/storage/index_data.json"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/")
def upload_pdf(file: UploadFile = File(...)):
    # -------- FILE TYPE VALIDATION --------
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded PDF
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Extract and chunk PDF
        pages = extract_text_from_pdf(file_path)
        new_chunks = split_into_chunks(pages, file.filename)

        # Load existing indexed data if present
        if os.path.exists(INDEX_FILE):
            with open(INDEX_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = {
                "documents": [],
                "all_chunks": [],
                "inverted_index": {}
            }

        # Remove old version if same file is re-uploaded
        data["documents"] = [doc for doc in data["documents"] if doc["filename"] != file.filename]
        data["all_chunks"] = [chunk for chunk in data["all_chunks"] if chunk["filename"] != file.filename]

        # Add document metadata
        data["documents"].append({
            "filename": file.filename,
            "pages_extracted": len(pages),
            "chunks_created": len(new_chunks)
        })

        # Add chunks
        data["all_chunks"].extend(new_chunks)

        # Rebuild global index
        data["inverted_index"] = build_inverted_index(data["all_chunks"])

        # Save updated data
        with open(INDEX_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        return {
            "filename": file.filename,
            "pages_extracted": len(pages),
            "chunks_created": len(new_chunks),
            "total_documents_indexed": len(data["documents"]),
            "total_chunks_indexed": len(data["all_chunks"]),
            "unique_terms": len(data["inverted_index"]),
            "sample_chunk": new_chunks[0]["text"][:300] if new_chunks else "No chunks found"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing PDF: {str(e)}"
        )