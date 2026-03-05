from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from app.core.database import get_db
from app.models.models import Execution, TaskExecution

router = APIRouter()

class ExecutionCreate(BaseModel):
    workflow_id: int

class ExecutionResponse(BaseModel):
    id: int
    workflow_id: int
    status: str
    progress: float
    started_at: datetime | None = None
    completed_at: datetime | None = None
    result: dict | None = None
    error: str | None = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class TaskExecutionResponse(BaseModel):
    id: int
    execution_id: int
    task_name: str
    status: str
    started_at: datetime | None = None
    completed_at: datetime | None = None
    input_data: dict | None = None
    output_data: dict | None = None
    error: str | None = None
    retry_count: int
    created_at: datetime
    
    class Config:
        from_attributes = True

@router.post("/", response_model=ExecutionResponse)
async def create_execution(exec: ExecutionCreate, db: Session = Depends(get_db)):
    """Start a new workflow execution"""
    db_exec = Execution(workflow_id=exec.workflow_id, status="pending")
    db.add(db_exec)
    db.commit()
    db.refresh(db_exec)
    return db_exec

@router.get("/", response_model=List[ExecutionResponse])
async def list_executions(
    workflow_id: Optional[int] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(Execution)
    if workflow_id:
        query = query.filter(Execution.workflow_id == workflow_id)
    if status:
        query = query.filter(Execution.status == status)
    return query.order_by(Execution.created_at.desc()).offset(skip).limit(limit).all()

@router.get("/{execution_id}", response_model=ExecutionResponse)
async def get_execution(execution_id: int, db: Session = Depends(get_db)):
    execution = db.query(Execution).filter(Execution.id == execution_id).first()
    if not execution:
        raise HTTPException(status_code=404, detail="Execution not found")
    return execution

@router.get("/{execution_id}/tasks", response_model=List[TaskExecutionResponse])
async def get_task_executions(execution_id: int, db: Session = Depends(get_db)):
    return db.query(TaskExecution).filter(TaskExecution.execution_id == execution_id).all()

@router.put("/{execution_id}/progress")
async def update_progress(
    execution_id: int,
    progress: float,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    execution = db.query(Execution).filter(Execution.id == execution_id).first()
    if not execution:
        raise HTTPException(status_code=404, detail="Execution not found")
    execution.progress = progress
    if status:
        execution.status = status
    if progress >= 100:
        execution.status = "completed"
        execution.completed_at = datetime.utcnow()
    db.commit()
    return {"status": "updated", "execution_id": execution_id, "progress": progress}

@router.post("/{execution_id}/cancel")
async def cancel_execution(execution_id: int, db: Session = Depends(get_db)):
    execution = db.query(Execution).filter(Execution.id == execution_id).first()
    if not execution:
        raise HTTPException(status_code=404, detail="Execution not found")
    execution.status = "cancelled"
    execution.completed_at = datetime.utcnow()
    db.commit()
    return {"status": "cancelled", "execution_id": execution_id}
