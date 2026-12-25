import os
import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("AI_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)
MODEL = "openai/gpt-oss-20b"

if "chat" not in st.session_state:
    st.session_state["chat"] = []

for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question")
if question:
    with st.chat_message("user"):
        st.write(question)
    st.session_state["chat"].append({"role": "user", "content": question})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model=MODEL,
                messages=st.session_state["chat"],
            )
            answer = response.choices[0].message.content
        st.write(answer)
    st.session_state["chat"].append({"role": "assistant", "content": answer})