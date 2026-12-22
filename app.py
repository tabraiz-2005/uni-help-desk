import streamlit as st
from groq import RateLimitError

import config
from llm import ask_groq
from rag import search

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Ask about attendance, exams, fees, hostel or library rules.")

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("GROQ_API_KEY is missing. Add it in the app's Secrets.")
    st.stop()


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            st.caption("📄 Source: " + ", ".join(message["sources"]))


def get_reply(question):
    try:
        chunks = search(question)
        if not chunks:
            return config.NOT_FOUND, []
        text = ask_groq(question, chunks, api_key)
        if text == config.NOT_FOUND:
            return text, []
        return text, list(dict.fromkeys(c["source"] for c in chunks))
    except RateLimitError:
        return "The help desk is busy. Please try again in a minute.", []
    except Exception as error:
        print(f"Help desk error: {error!r}")  # visible in the app logs only
        return "Something went wrong. Please try again later.", []


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question", max_chars=config.MAX_QUESTION_CHARS)
if question:
    user_message = {"role": "user", "content": question}
    st.session_state.messages.append(user_message)
    show(user_message)

    with st.spinner("Checking the documents..."):
        text, sources = get_reply(question)

    reply = {"role": "assistant", "content": text, "sources": sources}
    st.session_state.messages.append(reply)
    show(reply)
