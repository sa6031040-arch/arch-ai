import os

import streamlit as st

from ai import GeminiAPIError, generate_reply


st.set_page_config(
    page_title="ArchAI Studio",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🏛️ ArchAI Studio")
st.caption("A personal workspace for architectural design and modeling.")

with st.sidebar:
    st.header("Design tools")
    st.write("These buttons are placeholders for future integrations.")

    sketchup_clicked = st.button("🧊 SketchUp", use_container_width=True)
    revit_clicked = st.button("🏢 Revit", use_container_width=True)
    autocad_clicked = st.button("📐 AutoCAD", use_container_width=True)

    st.divider()
    st.caption("Connection status: no design software is connected yet.")

if sketchup_clicked:
    st.info("SketchUp integration is not implemented yet.")
if revit_clicked:
    st.info("Revit integration is not implemented yet.")
if autocad_clicked:
    st.info("AutoCAD integration is not implemented yet.")

st.subheader("Design chat")
api_key = os.getenv("GEMINI_API_KEY", "").strip()
model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"

if api_key:
    st.caption(f"Connected to Gemini ({model}). No software integrations are connected.")
else:
    st.warning(
        "AI chat is not configured. Set the GEMINI_API_KEY environment variable on the server, "
        "then restart the app. No mock replies are provided."
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.session_state.messages:
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
else:
    st.markdown(
        "Ask about architectural engineering, AutoCAD, SketchUp, Revit, BIM, MEP, interiors, or construction."
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input(
    "Ask an architectural design question…",
    disabled=not bool(api_key),
)
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Asking Gemini…"):
            try:
                answer = generate_reply(st.session_state.messages, api_key, model)
            except GeminiAPIError as error:
                st.error(str(error))
            else:
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})

st.divider()
st.caption("Floor-plan uploads and SketchUp, Revit, and AutoCAD connections are not included in this step.")
