# Multiverse Chatbot — Personality-Driven Conversational AI

Built for MirAI School of Technology's Virtual Summer Internship 2026, Assignment 2: "Upgrading the AI Multiverse."

## Overview

A Streamlit chat app that lets users converse with distinct AI personalities, powered by the Google Gemini API. Upgraded from a stateless, single-shot bot into a fully conversational, memory-aware application.

## Personalities

1. Samay Raina (comedy/chess-streamer parody)
2. Ravi Teja (mass hero parody)
3. Suresh Raina (cricket buddy parody)

These are lighthearted parody characters inspired by public personas, built for entertainment — not literal claims about what these real people think or say.

## Upgrades from the Original (Session 3) Version

1. **Bug fixes** — corrected the API call to use `generate_content`, and fixed the underlying issue so the user's actual message is now sent to the model.
2. **Conversation memory** — `st.session_state` stores full chat history and replays it to Gemini every turn.
3. **Proper system instructions** — personality prompts are passed via Gemini's `system_instruction` parameter instead of being embedded in the message content.
4. **Chat-style UI** — uses `st.chat_input` and `st.chat_message` for a scrolling thread instead of a single text box + button.
5. **Automatic history reset** — switching personalities mid-session clears prior context so characters don't bleed into each other.

## Tech Stack

- Streamlit (UI)
- Google Gemini API (`google-genai` SDK, `gemini-2.5-flash`)
- `python-dotenv` for API key management

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project root (copy `.env.example`) and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_actual_key_here
   ```
3. Run the app:
   ```
   streamlit run app.py
   ```

## Learning Outcomes

- Stateful vs. stateless AI applications
- Managing conversation context/memory with LLM APIs
- Debugging real API integration issues (method names, parameter structure)
- Building a natural chat UX with Streamlit's chat components
