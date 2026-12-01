from medical_singularity.prompts import NODE_INSTRUCTIONS, SYSTEM_PROMPT
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import os
def run_node(state, key):
    if not os.getenv("OPENAI_API_KEY"):
        text = "Demo mode: set OPENAI_API_KEY in .env to generate this section. No clinical data was fabricated."
    else:
        llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"), temperature=0.1)
        context = {k:v for k,v in state.items() if k.startswith("node") and v}
        response = llm.invoke([SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=f"Topic: {state['topic']}\nTask: {NODE_INSTRUCTIONS[key]}\nPrior context: {context}\nWrite in Persian, preserve English medical terms. Cite verifiable sources or disclose uncertainty.")])
        text = str(response.content)
    return {key: {"content": text}}
def n1(s): return run_node(s,"node1_evidence")
def n2(s): return run_node(s,"node2_systems")
def n3(s): return run_node(s,"node3_diagnostics")
def n4(s): return run_node(s,"node4_therapeutics")
def n5(s): return run_node(s,"node5_assessment")
def n6(s): return run_node(s,"node6_communication")
def n7(s): return run_node(s,"node7_future_trial")
