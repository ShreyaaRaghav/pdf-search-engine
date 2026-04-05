from fastapi import FastAPI
from app.routes import upload, search, documents

app = FastAPI(title="PDF Search Engine")

app.include_router(upload.router, prefix="/upload", tags=["Upload"])
app.include_router(search.router, prefix="/search", tags=["Search"])
app.include_router(documents.router, prefix="/doucuments", tags=["Documents"])

@app.get("/")
def home():
    return {"message": "PDF Search Engine is running"}