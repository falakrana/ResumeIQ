from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.analysis import AnalysisRequest, AnalysisResponse, RewriteRequest, RewriteResponse
from app.services.analysis_service import AnalysisService
from app.auth.dependencies import get_current_user
from typing import Dict
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/analysis", tags=["Analysis"])


@router.post("/run", response_model=AnalysisResponse)
async def run_analysis(
    request: AnalysisRequest,
    current_user: Dict = Depends(get_current_user)
):
    """Run resume analysis against job description"""
    
    try:
        result = await AnalysisService.analyze_resume(
            resume_text=request.resumeText,
            job_description=request.jobDescription,
            user_id=current_user["_id"],
            resume_id=request.resumeId
        )
        
        logger.info(f"Analysis completed for user: {current_user['email']}")
        
        return AnalysisResponse(**result)
        
    except Exception as e:
        logger.error(f"Error running analysis: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Analysis failed: {str(e)}"
        )


@router.post("/rewrite", response_model=RewriteResponse)
async def rewrite_text(
    request: RewriteRequest,
    current_user: Dict = Depends(get_current_user)
):
    """Rewrite text professionally using AI"""
    
    try:
        result = await AnalysisService.rewrite_text(
            text=request.text,
            context=request.context or "professional experience"
        )
        
        logger.info(f"Text rewritten for user: {current_user['email']}")
        
        return RewriteResponse(**result)
        
    except Exception as e:
        logger.error(f"Error rewriting text: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Text rewriting failed: {str(e)}"
        )
