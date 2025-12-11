# Leave Management System

A full-stack leave management application for educational institutions.

## Features
- 🎓 **Student Dashboard**: Submit leave requests and track their status
- 🛡️ **Warden Dashboard**: Review and approve/reject leave requests
- 📊 **Status Tracking**: Real-time status updates

## Tech Stack
- **Backend**: FastAPI + SQLite (SQLAlchemy)
- **Frontend**: React + Vite

## Setup

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Backend runs at: http://localhost:8000

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at: http://localhost:5173

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| POST | /me/leave-requests | Submit leave request |
| GET | /me/leave-requests | Get student's leaves |
| GET | /warden/leave-requests | Get all leaves |
| POST | /warden/leave-requests/{id}/decide | Grant/Reject leave |

## Status Flow
`PENDING_PARENT_APPROVAL` → `PARENT_APPROVED` → `LEAVE_GRANTED` / `LEAVE_REJECTED`
