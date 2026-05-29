from pydantic import BaseModel, Field
from typing import List, Optional


class AnalysisRequest(BaseModel):
    resumeText: str = Field(..., min_length=100)
    jobDescription: str = Field(..., min_length=50)
    resumeId: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "resumeText": "John Doe\nSoftware Engineer\n...",
                "jobDescription": "We are looking for a Senior Software Engineer...",
                "resumeId": "507f1f77bcf86cd799439011"
            }
        }


class AnalysisResponse(BaseModel):
    atsScore: float
    matchPercentage: float
    interviewReadinessScore: float
    missingSkills: List[str]
    matchedSkills: List[str]
    recommendedSkills: List[str]
    strengths: List[str]
    weaknesses: List[str]
    aiSuggestions: List[str]
    improvedSummary: Optional[str] = None
    reportId: str


class RewriteRequest(BaseModel):
    text: str = Field(..., min_length=10, max_length=1000)
    context: Optional[str] = "professional experience"
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "Built a website using React",
                "context": "professional experience"
            }
        }


class RewriteResponse(BaseModel):
    original: str
    rewritten: str
