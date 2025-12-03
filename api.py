from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.storage import load_lookup_table
from src.normalization import normalize_text
import os

app = FastAPI(title="Kurdish Name Standardization API")

# Load data on startup
DATA_PATH = os.path.join("data", "golden_dataset.json")
LOOKUP_TABLE = {}

@app.on_event("startup")
async def startup_event():
    global LOOKUP_TABLE
    print(f"Loading dataset from {DATA_PATH}...")
    LOOKUP_TABLE = load_lookup_table(DATA_PATH)
    print(f"Loaded {len(LOOKUP_TABLE)} variations.")

class NameRequest(BaseModel):
    name: str

from typing import Optional

class StandardNameResponse(BaseModel):
    input: str
    standard_form: Optional[str]
    variations: list
    found: bool

@app.post("/standardize", response_model=StandardNameResponse)
async def standardize_name(request: NameRequest):
    # 1. Normalize input
    normalized_input = normalize_text(request.name)
    
    # 2. Exact Lookup
    if normalized_input in LOOKUP_TABLE:
        entry = LOOKUP_TABLE[normalized_input]
        return {
            "input": request.name,
            "standard_form": entry["standard_form"],
            "variations": entry["variations"],
            "found": True
        }
    
    # 3. (Optional) Fuzzy Lookup could go here if exact match fails
    # For now, return not found
    return {
        "input": request.name,
        "standard_form": None,
        "variations": [],
        "found": False
    }

@app.get("/")
async def root():
    return {"message": "Welcome to the Kurdish Name Standardization API"}
