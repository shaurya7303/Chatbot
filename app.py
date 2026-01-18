import os
from dotenv import load_dotenv

from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st

load_dotenv()

os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT", "streamlit-chatbot")
os.environ["LANGCHAIN_TRACING_V2"] = "true"

st.set_page_config(
    page_title="LangChain ChatBot",
    layout="centered"
)


st.markdown(
    """
    <style>
    .chat-box {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 0.75rem;
        max-width: 90%;
        word-wrap: break-word;
    }
    .user {
        background-color: #65209E;
        margin-left: auto;
    }
    .assistant {
        background-color: #0EB228;
        margin-right: auto;
    }
    </style>
    """,
    unsafe_allow_html=True
)


prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a concise, accurate, and helpful AI assistant."),
    ("user", "{question}")
])


llm = Ollama(model="gemma3:1b")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser


if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("/**\ LangChain ChatBot")
st.caption("@SHAURYA")


for msg in st.session_state.messages:
    css_class = "user" if msg["role"] == "user" else "assistant"
    st.markdown(
        f'<div class="chat-box {css_class}">{msg["content"]}</div>',
        unsafe_allow_html=True
    )

with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input(
        "Ask something",
        placeholder="Type your question..."
    )
    submit = st.form_submit_button("Send")


if submit and user_input:
    
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.spinner("Thinking..."):
        response = chain.invoke({"question": user_input})

   
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    st.rerun()
