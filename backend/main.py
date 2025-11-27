from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import easyocr
import shutil
import os

app = FastAPI()

# CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize EasyOCR reader
reader = easyocr.Reader(['en'], gpu=False)

@app.get("/")
def root():
    return {"message": "Backend is running successfully!"}


@app.post("/ocr")
async def extract_text(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    file_location = f"temp_{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Perform OCR
    result = reader.readtext(file_location, detail=0)

    # Delete the temporary file
    os.remove(file_location)

    return {"text": result}
