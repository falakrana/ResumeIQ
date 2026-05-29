from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from bson import ObjectId


class ResumeModel(BaseModel):
    id: Optional[ObjectId] = Field(default=None, alias="_id")
    userId: str
    fileName: str
    extractedText: str
    uploadedAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class ResumeResponse(BaseModel):
    id: str = Field(..., alias="_id")
    userId: str
    fileName: str
    extractedText: str
    uploadedAt: datetime
    
    class Config:
        populate_by_name = True
