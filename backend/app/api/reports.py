from fastapi import APIRouter, HTTPException, status, Depends, Query
from app.auth.dependencies import get_current_user
from app.database.mongodb import get_database
from bson import ObjectId
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("")
async def get_reports(
    current_user: Dict = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    sort_by: str = Query("createdAt", regex="^(createdAt|atsScore|matchPercentage)$"),
    sort_order: str = Query("desc", regex="^(asc|desc)$")
):
    """Get user's analysis reports with pagination and sorting"""
    
    db = get_database()
    
    try:
        # Determine sort direction
        sort_direction = -1 if sort_order == "desc" else 1
        
        # Get reports
        reports = list(db.reports.find(
            {"userId": current_user["_id"]}
        ).sort(sort_by, sort_direction).skip(skip).limit(limit))
        
        # Get total count
        total = db.reports.count_documents({"userId": current_user["_id"]})
        
        # Convert ObjectId to string and format response
        for report in reports:
            report["_id"] = str(report["_id"])
            if report.get("resumeId"):
                report["resumeId"] = str(report["resumeId"])
        
        return {
            "reports": reports,
            "total": total,
            "skip": skip,
            "limit": limit
        }
        
    except Exception as e:
        logger.error(f"Error fetching reports: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch reports"
        )


@router.get("/summary")
async def get_reports_summary(current_user: Dict = Depends(get_current_user)):
    """Get summary of user's reports"""
    
    db = get_database()
    
    try:
        reports = list(db.reports.find(
            {"userId": current_user["_id"]},
            {"_id": 1, "atsScore": 1, "matchPercentage": 1, "interviewReadinessScore": 1, "createdAt": 1}
        ).sort("createdAt", -1).limit(10))
        
        for report in reports:
            report["_id"] = str(report["_id"])
        
        return {"reports": reports}
        
    except Exception as e:
        logger.error(f"Error fetching reports summary: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch reports summary"
        )


@router.get("/{report_id}")
async def get_report(
    report_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """Get specific report by ID"""
    
    db = get_database()
    
    try:
        report = db.reports.find_one({
            "_id": ObjectId(report_id),
            "userId": current_user["_id"]
        })
        
        if not report:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Report not found"
            )
        
        report["_id"] = str(report["_id"])
        if report.get("resumeId"):
            report["resumeId"] = str(report["resumeId"])
        
        return report
        
    except Exception as e:
        logger.error(f"Error fetching report: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch report"
        )


@router.delete("/{report_id}")
async def delete_report(
    report_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """Delete report"""
    
    db = get_database()
    
    try:
        result = db.reports.delete_one({
            "_id": ObjectId(report_id),
            "userId": current_user["_id"]
        })
        
        if result.deleted_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Report not found"
            )
        
        logger.info(f"Report deleted: {report_id}")
        
        return {"message": "Report deleted successfully"}
        
    except Exception as e:
        logger.error(f"Error deleting report: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete report"
        )


@router.get("/stats/dashboard")
async def get_dashboard_stats(current_user: Dict = Depends(get_current_user)):
    """Get dashboard statistics"""
    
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
        
        return {
            "totalAnalyses": total_analyses,
            "averageAtsScore": avg_ats_score,
            "bestResumeScore": best_resume_score,
            "recentReportsCount": recent_reports,
            "totalResumes": total_resumes
        }
        
    except Exception as e:
        logger.error(f"Error fetching dashboard stats: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch dashboard statistics"
        )
