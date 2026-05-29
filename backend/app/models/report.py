from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from bson import ObjectId


class ReportModel(BaseModel):
    id: Optional[ObjectId] = Field(default=None, alias="_id")
    userId: str
    resumeId: Optional[str] = None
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
    jobDescription: str
    resumeText: str
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class ReportResponse(BaseModel):
    id: str = Field(..., alias="_id")
    userId: str
    resumeId: Optional[str] = None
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
    jobDescription: str
    resumeText: str
    createdAt: datetime
    
    class Config:
        populate_by_name = True


class ReportSummary(BaseModel):
    id: str = Field(..., alias="_id")
    atsScore: float
    matchPercentage: float
    interviewReadinessScore: float
    createdAt: datetime
    
    class Config:
        populate_by_name = True
