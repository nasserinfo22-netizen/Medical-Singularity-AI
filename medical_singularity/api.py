from uuid import uuid4
from fastapi import FastAPI
from pydantic import BaseModel, Field
from medical_singularity.graph import build_graph, run_first_two, resume
app=FastAPI(title="Medical Singularity AI", version="0.1.0")
graph=build_graph()
class TopicRequest(BaseModel):
    topic:str=Field(min_length=2,max_length=300)
class ContinueRequest(BaseModel):
    thread_id:str
@app.post("/runs")
def start(body:TopicRequest):
    tid=str(uuid4())
    return {"thread_id":tid,"stage":"paused_after_node_2","state":run_first_two(graph,body.topic,tid)}
@app.post("/runs/continue")
def cont(body:ContinueRequest):
    return {"thread_id":body.thread_id,"stage":"completed","state":resume(graph,body.thread_id)}
