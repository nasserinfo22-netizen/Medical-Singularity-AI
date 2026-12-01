from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from medical_singularity.graph import build_graph, resume, run_first_two

app = FastAPI(
    title="Medical Singularity API",
    description="Seven-layer medical education workflow",
    version="0.1.0",
)


class RunRequest(BaseModel):
    topic: str = Field(min_length=2, max_length=300)


class ContinueRequest(BaseModel):
    thread_id: str = Field(min_length=1)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "Medical Singularity AI"}


@app.post("/runs")
def create_run(request: RunRequest):
    thread_id = str(uuid4())
    try:
        graph = build_graph()
        result = run_first_two(graph, request.topic.strip(), thread_id)
        return {
            "thread_id": thread_id,
            "status": "paused_after_layer_2",
            "result": result,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/runs/continue")
def continue_run(request: ContinueRequest):
    try:
        graph = build_graph()
        result = resume(graph, request.thread_id)
        return {
            "thread_id": request.thread_id,
            "status": "completed",
            "result": result,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
