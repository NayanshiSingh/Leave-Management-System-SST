from enum import Enum as PyEnum
from sqlalchemy import Column, Integer, String, Date, DateTime, Enum
from sqlalchemy.sql import func
from .database import Base

class LeaveStatus(str, PyEnum):
    PENDING_PARENT_APPROVAL = "PENDING_PARENT_APPROVAL"
    MESSAGE_SENT_TO_PARENT = "MESSAGE_SENT_TO_PARENT"
    PARENT_APPROVED = "PARENT_APPROVED"
    PARENT_REJECTED = "PARENT_REJECTED"
    LEAVE_GRANTED = "LEAVE_GRANTED"
    LEAVE_REJECTED = "LEAVE_REJECTED"

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    whatsapp_number = Column(String, nullable=False)
    parent_whatsapp_number = Column(String, nullable=False)

class Warden(Base):
    __tablename__ = "wardens"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, nullable=False)
    reason = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status = Column(String, default=LeaveStatus.PENDING_PARENT_APPROVAL)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
