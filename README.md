# Medical Singularity AI
Seven-node Persian-first medical education workflow using LangGraph, FastAPI and Streamlit.
## Nodes
1. Evidence and Health Economics
2. Systems Biology and Hypothetical Boardroom
3. Bayesian Bedside and AI Diagnostics
4. Therapeutics and Choosing Wisely
5. Assessment: exactly 50 flashcards, 50 MCQs, 5 vignettes
6. M&M and SPIKES
7. Future Trial Design
The graph pauses after Node 2 and resumes Nodes 3–7. SQLite checkpointing is enabled.
## Run
python -m venv .venv
pip install -r requirements.txt
Copy .env.example to .env, set OPENAI_API_KEY, then run: streamlit run app.py
API: uvicorn medical_singularity.api:app --reload
Educational use only; not for patient-specific diagnosis or treatment. Never fabricate citations, guideline classes, LOE, trial outcomes, NNT, NNH, LR, QALY or ICER. Simulated institutional perspectives are hypothetical.
import streamlit as st
import uuid

from medical_singularity.graph import (
    build_graph,
    run_first_two,
    resume,
)

st.set_page_config(
    page_title="Medical Singularity AI",
    page_icon="🧠",
    layout="wide",
)

st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    direction: rtl;
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

st.title("🧠 The Medical Singularity AI")
st.caption("سامانه آموزشی پزشکی مبتنی بر گردش‌کار هفت‌لایه")

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "result" not in st.session_state:
    st.session_state.result = None

topic = st.text_input(
    "موضوع پزشکی را وارد کنید:",
    placeholder="مثلاً: دیابت نوع ۲"
)

if st.button("اجرای لایه‌های ۱ و ۲", type="primary"):
    if not topic.strip():
        st.warning("ابتدا موضوع پزشکی را وارد کنید.")
    else:
        with st.spinner("در حال اجرای لایه‌های اول و دوم..."):
            try:
                graph = build_graph()
                st.session_state.thread_id = str(uuid.uuid4())
                st.session_state.result = run_first_two(
                    graph,
                    topic.strip(),
                    st.session_state.thread_id,
                )
                st.success("لایه‌های ۱ و ۲ اجرا شدند.")
            except Exception as exc:
                st.error(f"خطا در اجرا: {exc}")

result = st.session_state.result

if result:
    st.divider()
    st.subheader("لایه اول — شواهد و اقتصاد سلامت")
    st.markdown(
        result.get("node1_evidence", {}).get(
            "content", "خروجی موجود نیست."
        )
    )

    st.divider()
    st.subheader("لایه دوم — زیست‌شناسی سیستمی")
    st.markdown(
        result.get("node2_systems", {}).get(
            "content", "خروجی موجود نیست."
        )
    )

    st.info("گردش‌کار پس از لایه دوم متوقف شده است.")

    if st.button("ادامه لایه‌های ۳ تا ۷"):
        with st.spinner("در حال اجرای لایه‌های ۳ تا ۷..."):
            try:
                graph = build_graph()
                st.session_state.result = resume(
                    graph,
                    st.session_state.thread_id,
                )
                st.success("اجرای لایه‌های ۳ تا ۷ کامل شد.")
                st.rerun()
            except Exception as exc:
                st.error(f"خطا در ادامه اجرا: {exc}")

    result = st.session_state.result

    for key, title in [
        ("node3_diagnostics", "لایه سوم — تشخیص"),
        ("node4_therapeutics", "لایه چهارم — درمان"),
        ("node5_assessment", "لایه پنجم — آزمون"),
        ("node6_communication", "لایه ششم — ارتباط و ایمنی"),
        ("node7_future_trial", "لایه هفتم — طراحی مطالعه"),
    ]:
        if result.get(key):
            st.divider()
            st.subheader(title)
            st.markdown(result[key].get("content", ""))

st.divider()
st.caption(
    "این ابزار برای آموزش پزشکی طراحی شده و جایگزین "
    "قضاوت بالینی یا گایدلاین‌های معتبر نیست."
)
