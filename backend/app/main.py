"""
AI Task Orchestrator - Intelligent Task Scheduling & Orchestration
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from datetime import datetime

from app.core.database import engine, Base
from app.api import workflows, tasks, executions

Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Starting AI Task Orchestrator...")
    yield
    print("👋 Shutting down...")

app = FastAPI(
    title="AI Task Orchestrator",
    description="Intelligent task scheduling with DAG-based workflows",
    version="0.1.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(workflows.router, prefix="/api/workflows", tags=["workflows"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])
app.include_router(executions.router, prefix="/api/executions", tags=["executions"])

@app.get("/")
async def root():
    return {
        "name": "AI Task Orchestrator",
        "version": "0.1.0",
        "status": "running",
        "docs": "/docs"
    }

@app.get("/health")
async def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}
