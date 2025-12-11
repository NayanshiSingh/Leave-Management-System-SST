from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime
from typing import List
from pydantic import BaseModel

from ..database import get_db
from ..models import LeaveRequest, LeaveStatus
from ..schemas import LeaveRequestResponse

router = APIRouter()

class DecisionRequest(BaseModel):
    decision: str  # "GRANT" or "REJECT"

@router.get("/leave-requests", response_model=List[LeaveRequestResponse])
async def get_all_leave_requests(db: AsyncSession = Depends(get_db)):
    """Get all leave requests for the warden to review"""
    result = await db.execute(select(LeaveRequest))
    leaves = result.scalars().all()
    return leaves

@router.post("/leave-requests/{leave_id}/decide", response_model=LeaveRequestResponse)
async def decide_leave_request(
    leave_id: int,
    decision: DecisionRequest = Body(...),
    db: AsyncSession = Depends(get_db)
):
    """Warden makes final decision on a leave request"""
    result = await db.execute(
        select(LeaveRequest).where(LeaveRequest.id == leave_id)
    )
    leave = result.scalar_one_or_none()
    
    if leave is None:
        raise HTTPException(status_code=404, detail="Leave request not found")
    
    if decision.decision.upper() == "GRANT":
        leave.status = LeaveStatus.LEAVE_GRANTED
    elif decision.decision.upper() == "REJECT":
        leave.status = LeaveStatus.LEAVE_REJECTED
    else:
        raise HTTPException(status_code=400, detail="Decision must be 'GRANT' or 'REJECT'")
    
    leave.updated_at = datetime.now()
    await db.commit()
    await db.refresh(leave)
    
    return leave
