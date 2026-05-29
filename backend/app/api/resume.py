from fastapi import APIRouter, UploadFile, File, HTTPException, status, Depends
from app.auth.dependencies import get_current_user
from app.services.resume_parser import ResumeParser
from app.database.mongodb import get_database
from app.config.settings import settings
from bson import ObjectId
from datetime import datetime
from typing import Dict, List
import os
import aiofiles
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/resume", tags=["Resume"])

# Ensure upload directory exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    current_user: Dict = Depends(get_current_user)
):
    """Upload and parse resume PDF"""
    
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed"
        )
    
    # Validate file size
    contents = await file.read()
    if len(contents) > settings.MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File size exceeds maximum limit of {settings.MAX_FILE_SIZE / 1024 / 1024}MB"
        )
    
    # Save file
    file_path = os.path.join(settings.UPLOAD_DIR, f"{current_user['_id']}_{datetime.utcnow().timestamp()}_{file.filename}")
    
    try:
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(contents)
        
        # Extract text from PDF
        extracted_text = ResumeParser.extract_text_from_pdf(file_path)
        
        if not extracted_text or len(extracted_text) < 100:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Could not extract sufficient text from PDF. Please ensure the PDF is not scanned or image-based."
            )
        
        # Save to database
        db = get_database()
        resume_data = {
            "userId": current_user["_id"],
            "fileName": file.filename,
            "extractedText": extracted_text,
            "uploadedAt": datetime.utcnow()
        }
        
        result = db.resumes.insert_one(resume_data)
        resume_id = str(result.inserted_id)
        
        logger.info(f"Resume uploaded by user: {current_user['email']}")
        
        return {
            "resumeId": resume_id,
            "fileName": file.filename,
            "extractedText": extracted_text,
            "uploadedAt": resume_data["uploadedAt"]
        }
        
    except Exception as e:
        # Clean up file if error occurs
        if os.path.exists(file_path):
            os.remove(file_path)
        
        logger.error(f"Error uploading resume: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process resume: {str(e)}"
        )


@router.get("/history")
async def get_resume_history(current_user: Dict = Depends(get_current_user)):
    """Get user's resume upload history"""
    
    db = get_database()
    
    resumes = list(db.resumes.find(
        {"userId": current_user["_id"]}
    ).sort("uploadedAt", -1).limit(20))
    
    # Convert ObjectId to string
    for resume in resumes:
        resume["_id"] = str(resume["_id"])
    
    return {"resumes": resumes}


@router.get("/{resume_id}")
async def get_resume(
    resume_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """Get specific resume by ID"""
    
    db = get_database()
    
    try:
        resume = db.resumes.find_one({
            "_id": ObjectId(resume_id),
            "userId": current_user["_id"]
        })
        
        if not resume:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Resume not found"
            )
        
        resume["_id"] = str(resume["_id"])
        return resume
        
    except Exception as e:
        logger.error(f"Error fetching resume: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch resume"
        )


@router.delete("/{resume_id}")
async def delete_resume(
    resume_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """Delete resume"""
    
    db = get_database()
    
    try:
        result = db.resumes.delete_one({
            "_id": ObjectId(resume_id),
            "userId": current_user["_id"]
        })
        
        if result.deleted_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Resume not found"
            )
        
        logger.info(f"Resume deleted: {resume_id}")
        
        return {"message": "Resume deleted successfully"}
        
    except Exception as e:
        logger.error(f"Error deleting resume: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete resume"
        )
