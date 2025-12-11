from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime

from ..database import get_db
from ..models import LeaveRequest, LeaveStatus
from ..schemas import CreateLeaveRequest, LeaveRequestResponse

router = APIRouter()

@router.post("/", response_description="Add new leave request", response_model=LeaveRequestResponse)
async def create_leave_request(leave: CreateLeaveRequest, db: AsyncSession = Depends(get_db)):
    new_leave = LeaveRequest(
        student_id=leave.student_id,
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
    return new_leave

@router.get("/{id}", response_description="Get a single leave request", response_model=LeaveRequestResponse)
async def get_leave_request(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(LeaveRequest).where(LeaveRequest.id == id))
    leave = result.scalar_one_or_none()
    if leave is None:
        raise HTTPException(status_code=404, detail=f"Leave request {id} not found")
    return leave
