import streamlit as st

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
st.info(
    "Starter version: this chat interface is ready, but it does not connect to an AI model yet. "
    "No paid API is used, and replies below are clearly labeled as local demo replies."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask about a design idea…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = (
        "**Local demo reply — not AI-generated:** I received your message. "
        "ArchAI Studio's AI connection is not set up yet. In a later step, we can add "
        "a free/open-source model option and explain how to use it."
    )
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

st.divider()
st.caption("Built one step at a time. File uploads and design-software connections are not included in this starter step.")
