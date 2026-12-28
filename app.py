import streamlit as st
from google import genai

st.set_page_config(
    page_title="MyChatGPT",
    page_icon="🤖",
    layout="wide"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background: #10141f;
    color: white;
}
h1 {
    color: #8ab4ff;
}
.stChatMessage {
    border-radius: 15px;
}
[data-testid="stSidebar"] {
    background: #171d2b;
}
.stChatInput {
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

# Connect Gemini
try:
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )
except Exception:
    st.error("API key configuration error.")
    st.stop()

# Chat history
if "chats" not in st.session_state:
    st.session_state.chats = {"New Chat": []}

if "current_chat" not in st.session_state:
    st.session_state.current_chat = "New Chat"

# Sidebar
with st.sidebar:
    st.title("🤖 MyChatGPT")

    if st.button("＋ New Chat", use_container_width=True):
        name = f"Chat {len(st.session_state.chats) + 1}"
        st.session_state.chats[name] = []
        st.session_state.current_chat = name
        st.rerun()

    st.divider()
    st.subheader("Chat History")

    for name in st.session_state.chats:
        if st.button(name, key=name, use_container_width=True):
            st.session_state.current_chat = name
            st.rerun()

    st.divider()

    if st.button("🗑 Clear Current Chat"):
        st.session_state.chats[
            st.session_state.current_chat
        ] = []
        st.rerun()

# Current conversation
messages = st.session_state.chats[
    st.session_state.current_chat
]

st.title("MyChatGPT")
st.caption("Your personal AI assistant")

if not messages:
    st.markdown("### 👋 Hello! How can I help you?")
    st.write("Ask me anything. I'm here to help!")

    suggestions = [
        "Explain Python simply",
        "Write a short story",
        "What is Artificial Intelligence?",
        "Help me with my studies"
    ]

    for question in suggestions:
        if st.button(question, use_container_width=True):
            st.session_state.pending = question
            st.rerun()

# Display messages
for msg in messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
prompt = st.chat_input("Message MyChatGPT...")

if not prompt and "pending" in st.session_state:
    prompt = st.session_state.pop("pending")

if prompt:
    messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    history = "\n".join(
        f'{m["role"]}: {m["content"]}'
        for m in messages
    )

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=(
                        "You are MyChatGPT, a helpful AI assistant. "
                        "Answer clearly and simply.\n\n"
                        + history
                    )
                )

                answer = response.text or "No response received."
                st.markdown(answer)

                messages.append({
                    "role": "assistant",
                    "content": answer
                })

                # Name chat using first question
                if len(messages) == 2:
                    old_name = st.session_state.current_chat
                    new_name = prompt[:25]

                    if new_name not in st.session_state.chats:
                        st.session_state.chats[new_name] = messages
                        del st.session_state.chats[old_name]
                        st.session_state.current_chat = new_name

            except Exception as e:
                st.error(f"Something went wrong: {e}")
