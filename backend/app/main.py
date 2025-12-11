from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from .routers import leave, student, warden
from .database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan, title="Leave Management System")

# CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(leave.router, tags=["LeaveRequests"], prefix="/leave-requests")
app.include_router(student.router, tags=["Student"], prefix="/me")
app.include_router(warden.router, tags=["Warden"], prefix="/warden")

@app.get("/health", tags=["Root"])
async def read_root():
    return {"message": "Server is running"}
