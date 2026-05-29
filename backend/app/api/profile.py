from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.profile import UpdateProfileRequest, ProfileStatsResponse
from app.auth.dependencies import get_current_user
from app.database.mongodb import get_database
from bson import ObjectId
from typing import Dict
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/profile", tags=["Profile"])


@router.get("")
async def get_profile(current_user: Dict = Depends(get_current_user)):
    """Get user profile"""
    return current_user


@router.put("/update")
async def update_profile(
    request: UpdateProfileRequest,
    current_user: Dict = Depends(get_current_user)
):
    """Update user profile"""
    
    db = get_database()
    
    # Check if email is already taken by another user
    if request.email != current_user["email"]:
        existing_user = db.users.find_one({
            "email": request.email,
            "_id": {"$ne": ObjectId(current_user["_id"])}
        })
        
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already in use"
            )
    
    # Update user
    db.users.update_one(
        {"_id": ObjectId(current_user["_id"])},
        {"$set": {
            "name": request.name,
            "email": request.email
        }}
    )
    
    logger.info(f"Profile updated for user: {current_user['email']}")
    
    # Get updated user
    updated_user = db.users.find_one({"_id": ObjectId(current_user["_id"])})
    updated_user.pop("password", None)
    updated_user["_id"] = str(updated_user["_id"])
    
    return updated_user


@router.delete("/delete")
async def delete_account(current_user: Dict = Depends(get_current_user)):
    """Delete user account and all associated data"""
    
    db = get_database()
    user_id = current_user["_id"]
    
    try:
        # Delete user's resumes
        db.resumes.delete_many({"userId": user_id})
        
        # Delete user's reports
        db.reports.delete_many({"userId": user_id})
        
        # Delete user
        db.users.delete_one({"_id": ObjectId(user_id)})
        
        logger.info(f"Account deleted for user: {current_user['email']}")
        
        return {"message": "Account deleted successfully"}
        
    except Exception as e:
        logger.error(f"Error deleting account: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete account"
        )


@router.get("/stats", response_model=ProfileStatsResponse)
async def get_profile_stats(current_user: Dict = Depends(get_current_user)):
    """Get user profile statistics"""
    
    db = get_database()
    
    try:
        # Total analyses
        total_analyses = db.reports.count_documents({"userId": current_user["_id"]})
        
        # Average ATS score
        pipeline = [
            {"$match": {"userId": current_user["_id"]}},
            {"$group": {
                "_id": None,
                "avgAtsScore": {"$avg": "$atsScore"},
                "maxAtsScore": {"$max": "$atsScore"}
            }}
        ]
        
        result = list(db.reports.aggregate(pipeline))
        
        avg_ats_score = round(result[0]["avgAtsScore"], 2) if result else 0
        best_resume_score = round(result[0]["maxAtsScore"], 2) if result else 0
        
        # Recent reports count (last 7 days)
        from datetime import datetime, timedelta
        seven_days_ago = datetime.utcnow() - timedelta(days=7)
        recent_reports = db.reports.count_documents({
            "userId": current_user["_id"],
            "createdAt": {"$gte": seven_days_ago}
        })
        
        # Total resumes
        total_resumes = db.resumes.count_documents({"userId": current_user["_id"]})
        
        return ProfileStatsResponse(
            totalAnalyses=total_analyses,
            averageAtsScore=avg_ats_score,
            bestResumeScore=best_resume_score,
            recentReportsCount=recent_reports,
            totalResumes=total_resumes
        )
        
    except Exception as e:
        logger.error(f"Error fetching profile stats: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch profile statistics"
        )
