from pydantic import BaseModel, EmailStr, Field


class UpdateProfileRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "John Doe",
                "email": "john@example.com"
            }
        }


class ProfileStatsResponse(BaseModel):
    totalAnalyses: int
    averageAtsScore: float
    bestResumeScore: float
    recentReportsCount: int
    totalResumes: int
