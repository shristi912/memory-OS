import streamlit as st
from chatbot import get_response
from memory import remember, recall
st.write("APP VERSION 2")

st.set_page_config(
    page_title="MemoryOS",
    page_icon="🧠",
    layout="wide"
)
st.write("APP VERSION 2")

st.title("🧠 MemoryOS")
st.caption("AI That Never Forgets")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Type your message...")

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Memory Commands
    if prompt.lower().startswith("remember:"):
        text = prompt[9:].strip()
        remember(text)
        answer = "Test Success"

    elif prompt.lower() == "what do you remember?":
        answer = recall()

    else:
        answer = get_response(prompt)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)