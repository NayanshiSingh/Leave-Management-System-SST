from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime
from typing import List

from ..database import get_db
from ..models import LeaveRequest, LeaveStatus
from ..schemas import CreateLeaveRequest, LeaveRequestResponse

router = APIRouter()

@router.post("/leave-requests", response_model=LeaveRequestResponse)
async def create_student_leave_request(
    student_id: int,  # In real app, this comes from auth token
    leave: CreateLeaveRequest = Body(...),
    db: AsyncSession = Depends(get_db)
):
    """Student submits a new leave request"""
    new_leave = LeaveRequest(
        student_id=student_id,
        reason=leave.reason,
        start_date=leave.start_date,
        end_date=leave.end_date,
        status=LeaveStatus.PENDING_PARENT_APPROVAL,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )
    db.add(new_leave)
    await db.commit()
    await db.refresh(new_leave)
    
    # TODO: Trigger WhatsApp message here when integrated
    # For now, we skip the WhatsApp part
    
    return new_leave

@router.get("/leave-requests", response_model=List[LeaveRequestResponse])
async def get_student_leave_requests(
    student_id: int,  # In real app, this comes from auth token
    db: AsyncSession = Depends(get_db)
):
    """Get all leave requests for the logged-in student"""
    result = await db.execute(
        select(LeaveRequest).where(LeaveRequest.student_id == student_id)
    )
    leaves = result.scalars().all()
    return leaves
