import google.generativeai as genai
from app.config.settings import settings
import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

# Configure Gemini API
genai.configure(api_key=settings.GEMINI_API_KEY)


class GeminiService:
    """Service for interacting with Google Gemini API"""
    
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-2.5-flash')
    
    async def analyze_resume(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """Analyze resume against job description using Gemini AI"""
        
        prompt = f"""You are an ATS (Applicant Tracking System) Expert and Senior Technical Recruiter with 15+ years of experience.

Analyze the following resume against the provided job description and provide a comprehensive analysis.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Provide your analysis in the following JSON format (return ONLY valid JSON, no markdown or additional text):

{{
  "atsScore": <number between 0-100>,
  "matchPercentage": <number between 0-100>,
  "interviewReadinessScore": <number between 0-100>,
  "missingSkills": [<array of skills mentioned in JD but missing in resume>],
  "matchedSkills": [<array of skills that match between resume and JD>],
  "recommendedSkills": [<array of additional skills that would strengthen the application>],
  "strengths": [<array of 3-5 key strengths of the resume>],
  "weaknesses": [<array of 3-5 areas for improvement>],
  "aiSuggestions": [<array of 5-7 specific actionable suggestions to improve the resume>],
  "improvedSummary": "<a rewritten professional summary optimized for this job>"
}}

Scoring Guidelines:
- ATS Score: Based on keyword match, formatting, and ATS-friendliness
- Match Percentage: Overall fit between resume and job requirements
- Interview Readiness Score: Likelihood of getting an interview based on resume quality

Be specific, actionable, and professional in your analysis."""

        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            
            # Remove markdown code blocks if present
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            result_text = result_text.strip()
            
            # Parse JSON response
            analysis = json.loads(result_text)
            
            # Validate required fields
            required_fields = [
                'atsScore', 'matchPercentage', 'interviewReadinessScore',
                'missingSkills', 'matchedSkills', 'recommendedSkills',
                'strengths', 'weaknesses', 'aiSuggestions', 'improvedSummary'
            ]
            
            for field in required_fields:
                if field not in analysis:
                    raise ValueError(f"Missing required field: {field}")
            
            return analysis
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse Gemini response as JSON: {e}")
            logger.error(f"Response text: {result_text}")
            raise Exception("Failed to parse AI response. Please try again.")
        except Exception as e:
            logger.error(f"Error analyzing resume with Gemini: {e}")
            raise Exception(f"AI analysis failed: {str(e)}")
    
    async def rewrite_text(self, text: str, context: str = "professional experience") -> str:
        """Rewrite text professionally using Gemini AI"""
        
        prompt = f"""You are a professional resume writer and career coach.

Rewrite the following {context} bullet point to make it more professional, impactful, and ATS-friendly.

Original text:
{text}

Guidelines:
- Use strong action verbs
- Quantify achievements where possible
- Make it concise but impactful
- Use professional language
- Optimize for ATS systems
- Keep it to 1-2 sentences

Return ONLY the rewritten text, no additional commentary or formatting."""

        try:
            response = self.model.generate_content(prompt)
            rewritten = response.text.strip()
            
            # Remove quotes if present
            if rewritten.startswith('"') and rewritten.endswith('"'):
                rewritten = rewritten[1:-1]
            if rewritten.startswith("'") and rewritten.endswith("'"):
                rewritten = rewritten[1:-1]
            
            return rewritten
            
        except Exception as e:
            logger.error(f"Error rewriting text with Gemini: {e}")
            raise Exception(f"Text rewriting failed: {str(e)}")


# Singleton instance
gemini_service = GeminiService()
