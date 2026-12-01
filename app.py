import streamlit as st
from uuid import uuid4
from dotenv import load_dotenv
from medical_singularity.graph import build_graph, run_first_two, resume
load_dotenv()
st.set_page_config(page_title="Medical Singularity AI", page_icon="🧬", layout="wide")
st.markdown("""
    style>html,body,[data-testid='stAppViewContainer']{direction:rtl} div[data-testid='stMarkdownContainer']{text-align:right} code,pre{direction:ltr;text-align:left}
""", unsafe_allow_html=True)
st.title("🧬 Medical Singularity AI")
st.caption("سامانه آموزشی پزشکی هفت‌گرهی")
if "graph" not in st.session_state: st.session_state.graph=build_graph()
if "state" not in st.session_state: st.session_state.state=None
if "thread" not in st.session_state: st.session_state.thread=None
topic=st.text_input("موضوع پزشکی")
if st.button("اجرای لایه‌های ۱ و ۲", disabled=not topic.strip()):
    st.session_state.thread=str(uuid4())
    with st.spinner("در حال اجرا..."): st.session_state.state=run_first_two(st.session_state.graph,topic,st.session_state.thread)
s=st.session_state.state
if s:
    for title,key in [("لایه ۱","node1_evidence"),("لایه ۲","node2_systems")]:
        with st.expander(title,expanded=True): st.markdown((s.get(key) or {}).get("content",""))
    if st.button("ادامه لایه‌های ۳ تا ۷"):
        with st.spinner("در حال ادامه..."): st.session_state.state=resume(st.session_state.graph,st.session_state.thread)
        st.rerun()
    s=st.session_state.state
    for title,key in [("لایه ۳","node3_diagnostics"),("لایه ۴","node4_therapeutics"),("لایه ۵","node5_assessment"),("لایه ۶","node6_communication"),("لایه ۷","node7_future_trial")]:
        if s.get(key):
            with st.expander(title): st.markdown(s[key]["content"])
