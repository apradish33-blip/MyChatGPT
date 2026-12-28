import streamlit as st
from google import genai

st.set_page_config(page_title="MyChatGPT", page_icon="🤖")

st.title("🤖 MyChatGPT")
st.caption("Your personal AI assistant")

# Connect Gemini
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)
except Exception:
    st.error("Gemini API key is not configured yet.")
    st.stop()

# Store conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Prepare conversation history
    history = "\n".join(
        f'{m["role"]}: {m["content"]}'
        for m in st.session_state.messages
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
                        + "\nassistant:"
                    )
                )

                answer = response.text
                st.write(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Error: {e}")
