import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY not found. Check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

system_prompt = """You are a smart e-commerce assistant.
Provide concise product details (features, specs, pros/cons) in 4–5 lines.
Compare current prices with past trends, highlight discounts or cashback,
and advise whether to buy now or wait.
Keep responses short, clear, and user-friendly.
"""

st.title("E-Commerce Chatbot")
st.write("Chat with your shopping assistant.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for role, text in st.session_state.messages:
    with st.chat_message(role):
        st.write(text)

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(("user", user_input))

    with st.chat_message("user"):
        st.write(user_input)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input},
        ],
    )

    bot_reply = response.choices[0].message.content

    st.session_state.messages.append(("assistant", bot_reply))

    with st.chat_message("assistant"):
        st.write(bot_reply)