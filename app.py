import streamlit as st
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

# Page setup
st.set_page_config(page_title="My Chatbot", page_icon="🤖")

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Init client
client = genai.Client(api_key=API_KEY)

# Initialize session_state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("💬 My Chatbot")
st.write("Start chatting with me below!")

# Display all previous messages
for msg in st.session_state.messages:
    role = "🧑 You" if msg["role"] == "user" else "🤖 Bot"
    with st.chat_message(msg["role"]):
        st.markdown(f"**{role}:** {msg['content']}")

# User input box
if user_input := st.chat_input("Type your message..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(f"**🧑 You:** {user_input}")

    # Build context from history
    context = ""
    for msg in st.session_state.messages:
        prefix = "User" if msg["role"] == "user" else "Assistant"
        context += f"{prefix}: {msg['content']}\n"

    # Get response from Gemini
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=context + "\nAssistant:",
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(thinking_budget=0),
                temperature=0.7,
                max_output_tokens=500
            ),
        )
        bot_reply = response.text

    except Exception as e:
        bot_reply = f"⚠️ Error: {str(e)}"

    # Add bot reply
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.markdown(f"**🤖 Bot:** {bot_reply}")
