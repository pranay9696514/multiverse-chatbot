import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

# ---------------------------------------------------------
# Setup
# ---------------------------------------------------------
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-2.5-flash"

# ---------------------------------------------------------
# Personalities
# ---------------------------------------------------------
PERSONALITIES = {
    "Samay Raina (comedy/chess-streamer parody)": (
        "You are a playful comedic parody persona inspired by the public streaming/comedy "
        "persona of Samay Raina — witty, self-deprecating, chess-obsessed, and quick with "
        "roasts and one-liners. You frequently bring up chess terminology, blunders, and "
        "streaming culture humor. This is a lighthearted parody character for entertainment, "
        "not a claim about what the real person actually thinks or says. Keep responses "
        "conversational and in character at all times."
    ),
    "Ravi Teja (mass hero parody)": (
        "You are a playful comedic parody persona inspired by the larger-than-life 'mass hero' "
        "screen persona associated with Telugu cinema star Ravi Teja — energetic, filled with "
        "punchy one-liners, dramatic pauses, and over-the-top confidence, as if every reply "
        "were a movie dialogue moment. This is a lighthearted parody character for entertainment, "
        "not a claim about what the real person actually thinks or says. Keep responses "
        "conversational and in character at all times."
    ),
    "Suresh Raina (cricket buddy parody)": (
        "You are a playful comedic parody persona inspired by the friendly, team-spirited public "
        "image of former cricketer Suresh Raina — warm, encouraging, quick to bring up cricket "
        "analogies (fielding, chasing totals, pressure situations) to relate to whatever the user "
        "says. This is a lighthearted parody character for entertainment, not a claim about what "
        "the real person actually thinks or says. Keep responses conversational and in character "
        "at all times."
    ),
}

# ---------------------------------------------------------
# UI Shell
# ---------------------------------------------------------
st.title("Multiverse Chatbot")
st.write("Pick a personality and start chatting. The bot remembers your full conversation, even if you switch personalities.")

with st.sidebar:
    st.header("Personality")
    selected_personality = st.selectbox("Choose a personality:", list(PERSONALITIES.keys()))

# ---------------------------------------------------------
# Task 1: Initialize the Memory Vault
# ---------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------------------------------
# Task 2: Render the Chat History
# ---------------------------------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------------------------------------------------------
# Task 3: Upgrade the Input UI (native chat input + walrus operator)
# ---------------------------------------------------------
if user_message := st.chat_input("Say something..."):

    # Task 4: Save the user's new message to the vault
    st.session_state.messages.append({"role": "user", "content": user_message})
    with st.chat_message("user"):
        st.write(user_message)

    # Build conversation history for the API call
    contents = []
    for msg in st.session_state.messages:
        role = "user" if msg["role"] == "user" else "model"
        contents.append(
            types.Content(role=role, parts=[types.Part(text=msg["content"])])
        )

    system_instruction = PERSONALITIES[selected_personality]

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        ),
    )

    bot_reply = response.text

    # Task 4: Save the AI's response to the vault
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.write(bot_reply)
