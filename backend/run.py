import uvicorn

if __name__ == "__main__":
    print("🚀 Starting AI Task Orchestrator...")
    print("📍 API: http://localhost:8003")
    print("📖 Docs: http://localhost:8003/docs")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8003, reload=True)
