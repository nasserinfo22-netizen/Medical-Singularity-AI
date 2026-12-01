import uuid

import streamlit as st
from dotenv import load_dotenv

from medical_singularity.graph import build_graph, resume, run_first_two

load_dotenv()

st.set_page_config(
    page_title="Medical Singularity AI",
    page_icon="🧠",
    layout="wide",
)

st.markdown(
    """
    &lt;style&gt;
    .stApp {
        direction: rtl;
        text-align: right;
    }
    &lt;/style&gt;
    """,
    unsafe_allow_html=True,
)

st.title("🧠 The Medical Singularity AI")
st.caption("سامانه آموزشی پزشکی مبتنی بر گردش‌کار هفت‌لایه")


@st.cache_resource
def get_graph():
    return build_graph()


if "thread_id" not in st.session_state:
    st.session_state.thread_id = None
if "result" not in st.session_state:
    st.session_state.result = None
if "completed" not in st.session_state:
    st.session_state.completed = False

topic = st.text_input(
    "موضوع پزشکی را وارد کنید:",
    placeholder="مثلاً: دیابت نوع ۲",
)

if st.button(
    "اجرای لایه‌های ۱ و ۲",
    type="primary",
    disabled=not topic.strip(),
):
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.result = None
    st.session_state.completed = False

    try:
        with st.spinner("در حال اجرای لایه‌های ۱ و ۲..."):
            st.session_state.result = run_first_two(
                get_graph(),
                topic.strip(),
                st.session_state.thread_id,
            )
        st.success("لایه‌های ۱ و ۲ اجرا شدند.")
    except Exception as exc:
        st.error(f"خطا در اجرای گردش‌کار: {exc}")

result = st.session_state.result

if result:
    for title, key in [
        ("لایه اول — شواهد و اقتصاد سلامت", "node1_evidence"),
        ("لایه دوم — زیست‌شناسی سیستمی", "node2_systems"),
    ]:
        st.divider()
        st.subheader(title)
        st.markdown(
            (result.get(key) or {}).get("content", "خروجی موجود نیست.")
        )

    if not st.session_state.completed:
        st.info("گردش‌کار پس از لایه دوم متوقف شده است.")

        if st.button("ادامه لایه‌های ۳ تا ۷"):
            try:
                with st.spinner("در حال اجرای لایه‌های ۳ تا ۷..."):
                    st.session_state.result = resume(
                        get_graph(),
                        st.session_state.thread_id,
                    )
                    st.session_state.completed = True
                st.rerun()
            except Exception as exc:
                st.error(f"خطا در ادامه گردش‌کار: {exc}")

    if st.session_state.completed:
        for title, key in [
            ("لایه سوم — تشخیص", "node3_diagnostics"),
            ("لایه چهارم — درمان", "node4_therapeutics"),
            ("لایه پنجم — آزمون", "node5_assessment"),
            ("لایه ششم — ارتباط و ایمنی", "node6_communication"),
            ("لایه هفتم — طراحی مطالعه", "node7_future_trial"),
        ]:
            st.divider()
            st.subheader(title)
            st.markdown(
                (st.session_state.result.get(key) or {}).get(
                    "content", "خروجی موجود نیست."
                )
            )

st.divider()
st.caption(
    "این ابزار برای آموزش پزشکی طراحی شده و جایگزین قضاوت بالینی، "
    "تشخیص بیمار یا گایدلاین‌های معتبر نیست."
)
