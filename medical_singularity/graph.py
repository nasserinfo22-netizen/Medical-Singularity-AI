import os, sqlite3
from pathlib import Path
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from medical_singularity.state import MedicalState
from medical_singularity.nodes import n1,n2,n3,n4,n5,n6,n7
def build_graph():
    path=Path(os.getenv("DATABASE_PATH","data/checkpoints.sqlite"))
    path.parent.mkdir(parents=True,exist_ok=True)
    conn=sqlite3.connect(str(path),check_same_thread=False)
    saver=SqliteSaver(conn); saver.setup()
    g=StateGraph(MedicalState)
    for name,fn in [("n1",n1),("n2",n2),("n3",n3),("n4",n4),("n5",n5),("n6",n6),("n7",n7)]: g.add_node(name,fn)
    g.set_entry_point("n1")
    for a,b in [("n1","n2"),("n2","n3"),("n3","n4"),("n4","n5"),("n5","n6"),("n6","n7"),("n7",END)]: g.add_edge(a,b)
    return g.compile(checkpointer=saver,interrupt_after=["n2"])
def run_first_two(graph,topic,thread_id):
    cfg={"configurable":{"thread_id":thread_id}}
    graph.invoke({"topic":topic},cfg)
    return graph.get_state(cfg).values
def resume(graph,thread_id):
    cfg={"configurable":{"thread_id":thread_id}}
    graph.invoke(None,cfg)
    return graph.get_state(cfg).values
