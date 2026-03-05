# AI Task Orchestrator

Intelligent task scheduling with DAG-based workflows.

## 🌟 Features

- **📊 DAG Workflows**: Define complex task dependencies
- **⚡ Parallel Execution**: Run independent tasks concurrently
- **🔄 Retry Policy**: Automatic retry with backoff
- **📈 Progress Tracking**: Real-time execution monitoring
- **🎯 Task Templates**: Reusable task definitions

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | FastAPI + SQLAlchemy |
| **Database** | SQLite / PostgreSQL |
| **Queue** | Celery + Redis |
| **Frontend** | Next.js 15 |

## 📦 Quick Start

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

API: http://localhost:8003

## 🔌 API Endpoints

### Workflows
- POST /api/workflows/ - Create workflow
- GET /api/workflows/ - List workflows
- PUT /api/workflows/{id}/activate - Activate workflow

### Tasks
- POST /api/tasks/ - Create task template
- GET /api/tasks/ - List tasks

### Executions
- POST /api/executions/ - Start execution
- GET /api/executions/ - List executions
- PUT /api/executions/{id}/progress - Update progress

## 📄 License

MIT
