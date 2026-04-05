from fastapi import APIRouter, HTTPException
import os
import json
from app.services.indexer import build_inverted_index

router = APIRouter()

UPLOAD_DIR = "app/storage/uploads"
INDEX_FILE = "app/storage/index_data.json"

@router.get("/")
def get_documents():
    if not os.path.exists(INDEX_FILE):
        return {
            "total_documents": 0,
            "documents": []
        }

    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "total_documents": len(data.get("documents", [])),
        "documents": data.get("documents", [])
    }


@router.delete("/{filename}")
def delete_document(filename: str):
    if not os.path.exists(INDEX_FILE):
        raise HTTPException(status_code=404, detail="No indexed documents found.")

    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    documents = data.get("documents", [])
    all_chunks = data.get("all_chunks", [])

    # Check if file exists in indexed documents
    file_exists = any(doc["filename"] == filename for doc in documents)

    if not file_exists:
        raise HTTPException(status_code=404, detail=f"Document '{filename}' not found.")

    # Remove document metadata
    documents = [doc for doc in documents if doc["filename"] != filename]

    # Remove related chunks
    all_chunks = [chunk for chunk in all_chunks if chunk["filename"] != filename]

    # Rebuild inverted index
    inverted_index = build_inverted_index(all_chunks)

    # Update data
    updated_data = {
        "documents": documents,
        "all_chunks": all_chunks,
        "inverted_index": inverted_index
    }

    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(updated_data, f, indent=4, ensure_ascii=False)

    # Remove actual uploaded PDF file from storage
    file_path = os.path.join(UPLOAD_DIR, filename)
    if os.path.exists(file_path):
        os.remove(file_path)

    return {
        "message": f"Document '{filename}' deleted successfully.",
        "remaining_documents": len(documents),
        "remaining_chunks": len(all_chunks),
        "remaining_unique_terms": len(inverted_index)
    }