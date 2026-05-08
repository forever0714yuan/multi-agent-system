from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Task(BaseModel):
    task: str

@app.get("/")
def health():
    return {"status": "running"}

@app.post("/execute")
def execute(task: Task):
    return {
        "planner": "Task planned",
        "analysis": "Business metrics analyzed",
        "strategy": "Growth strategy generated",
        "review": "Report reviewed",
        "task": task.task
    }