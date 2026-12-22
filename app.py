import json
import streamlit as st
from calc_core import calculate

st.set_page_config(page_title="Python Calculator", page_icon="🧮")
st.title("Python Calculator")

ops = ["+", "-", "*", "/", "**", "%", "sqrt"]
op = st.selectbox("العملية الحسابية", ops)

a = st.number_input("الرقم الأول", value=0.0, step=1.0)
b = None
if op != "sqrt":
    b = st.number_input("الرقم الثاني", value=0.0, step=1.0)

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("احسب"):
    try:
        result = calculate(a, op) if op == "sqrt" else calculate(a, op, b)
        entry = f"sqrt({a}) = {result}" if op == "sqrt" else f"{a} {op} {b} = {result}"
        st.session_state.history.append(entry)
        st.success(f"النتيجة: {result}")
    except (ZeroDivisionError, ValueError) as exc:
        st.error(f"خطأ: {exc}")

if st.session_state.history:
    st.subheader("سجل العمليات")
    for item in reversed(st.session_state.history):
        st.write(f"- {item}")

    txt_data = "\n".join(
        f"{i + 1}. {item}" for i, item in enumerate(st.session_state.history)
    )
    json_data = json.dumps(st.session_state.history, ensure_ascii=False, indent=2)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "تحميل TXT",
            data=txt_data.encode("utf-8"),
            file_name="history.txt",
            mime="text/plain",
        )
    with col2:
        st.download_button(
            "تحميل JSON",
            data=json_data.encode("utf-8"),
            file_name="history.json",
            mime="application/json",
        )
