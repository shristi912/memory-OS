import streamlit as st
from chatbot import get_response
def remember(text):
    st.session_state.memory.append(text)

def recall():
    if "memory" not in st.session_state or len(st.session_state.memory) == 0:
        return "I don't remember anything yet."

    return "I remember:\n\n" + "\n".join([f"- {item}" for item in st.session_state.memory])

st.set_page_config(page_title="MemoryOS", page_icon="🧠", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}
.main-title {
    font-size: 46px;
    font-weight: 800;
    text-align: center;
    color: #ffffff;
}
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
    margin-bottom: 30px;
}
.card {
    background: rgba(255,255,255,0.08);
    padding: 18px;
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.15);
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🧠 MemoryOS")
    st.write("AI That Never Forgets")
    st.markdown("---")
    st.subheader("Commands")
    st.code("Remember: My name is Sunny")
    st.code("What do you remember?")
    st.code("What is my name?")
    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    if st.button("🧹 Clear Memory"):
        st.session_state.memory = []
        st.success("Memory cleared!")

st.markdown('<div class="main-title">🧠 MemoryOS</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Your AI assistant with long-term memory powered by Gemini + Cognee-ready architecture</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="card">💬 <b>AI Chat</b><br>Ask anything naturally.</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">🧠 <b>Memory</b><br>Stores important facts.</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">🚀 <b>Hackathon Ready</b><br>Built for Cognee memory agents.</div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "memory" not in st.session_state:
    st.session_state.memory = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask MemoryOS anything...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    lower_prompt = prompt.lower().strip()

    if lower_prompt.startswith("remember:"):
        text = prompt.split(":", 1)[1].strip()
        if text.lower().startswith("my name is"):
            name = text[10:].strip()
            remember(f"User name: {name}")
        else:
            remember(text)
        answer = f"✅ Saved to MemoryOS memory: **{text}**"

    elif lower_prompt in ["what do you remember?", "what do you remember"]:
        answer = recall()

    else:
        if "what is my name" in lower_prompt:
            memory = recall()

            if "User name:" in memory:
                name = memory.split("User name:")[1].split("\n")[0].strip()
                answer = f"Your name is {name}."
            else:
                answer = "I don't know your name yet."
        else:
            memory_context = recall()

            final_prompt = f"""
You are MemoryOS.

Known memory:
{memory_context}

Answer the user's question using the memory if relevant.

User:
{prompt}
"""

            answer = get_response(final_prompt)

    st.session_state.messages.append({"role": "assistant", "content": answer})

    with st.chat_message("assistant"):
        st.markdown(answer)