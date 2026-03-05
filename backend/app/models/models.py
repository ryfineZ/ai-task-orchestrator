from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, JSON, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Workflow(Base):
    """Workflow definition with DAG structure"""
    __tablename__ = "workflows"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    status = Column(String(20), default="draft")  # draft, active, paused, archived
    dag_definition = Column(JSON)  # {nodes: [], edges: []}
    schedule = Column(String(100))  # cron expression
    max_parallel = Column(Integer, default=3)
    retry_policy = Column(JSON)  # {max_retries: 3, backoff: "exponential"}
    timeout = Column(Integer, default=3600)  # seconds
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    executions = relationship("Execution", back_populates="workflow")

class Task(Base):
    """Task template"""
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    task_type = Column(String(50))  # http, script, ai_agent, data_transform
    config = Column(JSON)  # task-specific configuration
    input_schema = Column(JSON)  # expected input format
    output_schema = Column(JSON)  # expected output format
    timeout = Column(Integer, default=60)
    created_at = Column(DateTime, default=datetime.utcnow)

class Execution(Base):
    """Workflow execution instance"""
    __tablename__ = "executions"
    
    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflows.id"))
    status = Column(String(20), default="pending")  # pending, running, completed, failed, cancelled
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    progress = Column(Float, default=0.0)
    result = Column(JSON)
    error = Column(Text)
    metrics = Column(JSON)  # {duration: 0, tasks_completed: 0, tasks_failed: 0}
    created_at = Column(DateTime, default=datetime.utcnow)
    
    workflow = relationship("Workflow", back_populates="executions")
    task_executions = relationship("TaskExecution", back_populates="execution")

class TaskExecution(Base):
    """Individual task execution"""
    __tablename__ = "task_executions"
    
    id = Column(Integer, primary_key=True, index=True)
    execution_id = Column(Integer, ForeignKey("executions.id"))
    task_name = Column(String(200))
    status = Column(String(20), default="pending")  # pending, running, completed, failed, skipped
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    input_data = Column(JSON)
    output_data = Column(JSON)
    error = Column(Text)
    retry_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    execution = relationship("Execution", back_populates="task_executions")
