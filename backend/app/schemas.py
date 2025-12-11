from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional
from .models import LeaveStatus

class CreateLeaveRequest(BaseModel):
    student_id: int = Field(...)
    reason: str = Field(...)
    start_date: date = Field(...)
    end_date: date = Field(...)

    class Config:
        json_schema_extra = {
            "example": {
                "student_id": 1,
                "reason": "Family function",
                "start_date": "2023-11-01",
                "end_date": "2023-11-05"
            }
        }

class LeaveRequestResponse(BaseModel):
    id: int
    student_id: int
    reason: str
    start_date: date
    end_date: date
    status: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
