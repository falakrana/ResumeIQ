from typing import Dict, Any
from app.services.gemini_service import gemini_service
from app.services.resume_parser import ResumeParser
from app.database.mongodb import get_database
from bson import ObjectId
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class AnalysisService:
    """Service for resume analysis operations"""
    
    @staticmethod
    async def analyze_resume(
        resume_text: str,
        job_description: str,
        user_id: str,
        resume_id: str = None
    ) -> Dict[str, Any]:
        """Perform comprehensive resume analysis"""
        
        try:
            # Get AI analysis from Gemini
            ai_analysis = await gemini_service.analyze_resume(resume_text, job_description)
            
            # Extract additional information using resume parser
            resume_skills = ResumeParser.extract_skills(resume_text)
            jd_keywords = ResumeParser.extract_keywords_from_job_description(job_description)
            keyword_density = ResumeParser.calculate_keyword_density(resume_text, jd_keywords)
            
            # Enhance matched skills with parser results
            all_matched_skills = list(set(ai_analysis['matchedSkills'] + resume_skills))
            
            # Save report to database
            db = get_database()
            report_data = {
                "userId": user_id,
                "resumeId": resume_id,
                "atsScore": ai_analysis['atsScore'],
                "matchPercentage": ai_analysis['matchPercentage'],
                "interviewReadinessScore": ai_analysis['interviewReadinessScore'],
                "missingSkills": ai_analysis['missingSkills'],
                "matchedSkills": all_matched_skills,
                "recommendedSkills": ai_analysis['recommendedSkills'],
                "strengths": ai_analysis['strengths'],
                "weaknesses": ai_analysis['weaknesses'],
                "aiSuggestions": ai_analysis['aiSuggestions'],
                "improvedSummary": ai_analysis.get('improvedSummary'),
                "jobDescription": job_description,
                "resumeText": resume_text,
                "createdAt": datetime.utcnow()
            }
            
            result = db.reports.insert_one(report_data)
            report_id = str(result.inserted_id)
            
            # Return analysis with report ID
            return {
                "atsScore": ai_analysis['atsScore'],
                "matchPercentage": ai_analysis['matchPercentage'],
                "interviewReadinessScore": ai_analysis['interviewReadinessScore'],
                "missingSkills": ai_analysis['missingSkills'],
                "matchedSkills": all_matched_skills,
                "recommendedSkills": ai_analysis['recommendedSkills'],
                "strengths": ai_analysis['strengths'],
                "weaknesses": ai_analysis['weaknesses'],
                "aiSuggestions": ai_analysis['aiSuggestions'],
                "improvedSummary": ai_analysis.get('improvedSummary'),
                "reportId": report_id
            }
            
        except Exception as e:
            logger.error(f"Error in resume analysis: {e}")
            raise
    
    @staticmethod
    async def rewrite_text(text: str, context: str = "professional experience") -> Dict[str, str]:
        """Rewrite text professionally"""
        
        try:
            rewritten = await gemini_service.rewrite_text(text, context)
            
            return {
                "original": text,
                "rewritten": rewritten
            }
            
        except Exception as e:
            logger.error(f"Error rewriting text: {e}")
            raise
