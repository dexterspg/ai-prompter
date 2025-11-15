from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import os
import uuid
import shutil
from datetime import datetime

from config import settings
from utils.excel_processor import ExcelProcessor
from utils.ai_service import AIService

app = FastAPI(
    title="AI Excel Analyzer",
    description="AI-powered Excel data analysis application",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for uploaded files (use database in production)
file_storage = {}

# Initialize services
excel_processor = ExcelProcessor()


class AnalyzeRequest(BaseModel):
    file_id: str
    prompt: str
    sheet_name: Optional[str] = None


class AnalyzeResponse(BaseModel):
    response: str
    model: str
    tokens_used: dict


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Excel Analyzer API",
        "version": "1.0.0",
        "endpoints": {
            "upload": "/api/upload",
            "analyze": "/api/analyze",
            "data": "/api/data/{file_id}"
        }
    }


@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload and process Excel file

    Args:
        file: Excel file (.xlsx or .xls)

    Returns:
        File ID and processed data
    """
    # Validate file type
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload an Excel file (.xlsx or .xls)"
        )

    try:
        # Generate unique file ID
        file_id = str(uuid.uuid4())
        file_extension = os.path.splitext(file.filename)[1]
        file_path = f"uploads/{file_id}{file_extension}"

        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process Excel file
        excel_data = excel_processor.read_excel(file_path)

        # Store file information
        file_storage[file_id] = {
            "id": file_id,
            "original_filename": file.filename,
            "file_path": file_path,
            "upload_time": datetime.now().isoformat(),
            "data": excel_data
        }

        return JSONResponse(content={
            "file_id": file_id,
            "filename": file.filename,
            "data": excel_data
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")


@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze_data(request: AnalyzeRequest):
    """
    Analyze uploaded Excel data using AI

    Args:
        request: Analysis request containing file_id, prompt, and optional sheet_name

    Returns:
        AI analysis response
    """
    # Check if file exists
    if request.file_id not in file_storage:
        raise HTTPException(status_code=404, detail="File not found")

    try:
        file_info = file_storage[request.file_id]
        excel_data = file_info["data"]

        # Determine which sheet to analyze
        sheet_name = request.sheet_name
        if not sheet_name:
            # Use first sheet if not specified
            sheet_name = excel_data["sheet_names"][0]

        if sheet_name not in excel_data["sheets"]:
            raise HTTPException(status_code=400, detail=f"Sheet '{sheet_name}' not found")

        # Get sheet data
        sheet_data = excel_data["sheets"][sheet_name]

        # Convert to DataFrame for context
        import pandas as pd
        df = pd.DataFrame(sheet_data["data"])

        # Generate context string
        data_context = excel_processor.dataframe_to_context_string(df)

        # Initialize AI service
        ai_service = AIService(api_key=settings.openai_api_key)

        # Analyze data
        result = ai_service.analyze_data(data_context, request.prompt)

        return AnalyzeResponse(**result)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.get("/api/data/{file_id}")
async def get_file_data(file_id: str):
    """
    Retrieve uploaded file data

    Args:
        file_id: Unique file identifier

    Returns:
        File data and metadata
    """
    if file_id not in file_storage:
        raise HTTPException(status_code=404, detail="File not found")

    file_info = file_storage[file_id]

    return JSONResponse(content={
        "file_id": file_info["id"],
        "filename": file_info["original_filename"],
        "upload_time": file_info["upload_time"],
        "data": file_info["data"]
    })


@app.delete("/api/data/{file_id}")
async def delete_file(file_id: str):
    """
    Delete uploaded file

    Args:
        file_id: Unique file identifier

    Returns:
        Success message
    """
    if file_id not in file_storage:
        raise HTTPException(status_code=404, detail="File not found")

    try:
        file_info = file_storage[file_id]

        # Delete physical file
        if os.path.exists(file_info["file_path"]):
            os.remove(file_info["file_path"])

        # Remove from storage
        del file_storage[file_id]

        return {"message": "File deleted successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting file: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.backend_port)
