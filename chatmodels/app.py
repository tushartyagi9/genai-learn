from dotenv import load_dotenv
import streamlit as st

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)

# ---------------- LOAD ENV ----------------
load_dotenv()

# ---------------- MODEL ----------------
model = ChatMistralAI(
    model="mistral-small-2603",
    temperature=0.9,
    max_tokens=100
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Mood ChatBot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Mood ChatBot")

# ---------------- SIDEBAR ----------------
st.sidebar.header("Choose AI Mood")

mood_option = st.sidebar.selectbox(
    "Select Mood",
    ["Sad AI", "Angry AI", "Funny AI", "Normal AI"]
)

# ---------------- MOOD LOGIC ----------------
if mood_option == "Sad AI":
    mood = "You are a sad AI, interact sadly everytime"

elif mood_option == "Angry AI":
    mood = "You are an angry AI, interact aggressively everytime"

elif mood_option == "Funny AI":
    mood = "You are funny AI"

else:
    mood = "Normal"

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=mood)
    ]

if "current_mood" not in st.session_state:
    st.session_state.current_mood = mood

# Reset messages if mood changes
if st.session_state.current_mood != mood:
    st.session_state.messages = [
        SystemMessage(content=mood)
    ]
    st.session_state.current_mood = mood

# ---------------- DISPLAY CHAT ----------------
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# ---------------- CHAT INPUT ----------------
prompt = st.chat_input("Type your message...")

if prompt:

    # User message
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.write(prompt)

    # AI response
    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)