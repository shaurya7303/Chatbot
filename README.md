# LangChain ChatBot (Streamlit + Ollama)

A simple, local AI chatbot built using LangChain, Ollama, and Streamlit.
The app runs fully offline with local LLMs and provides a clean chat-style interface.

### Features

Chat-based UI using Streamlit

Local LLM inference via Ollama (gemma3:1b)

LangChain prompt + chain architecture

Session-based conversation memory

LangSmith tracing support (optional)

### Tech Stack

Python

Streamlit

LangChain

Ollama

python-dotenv

## Setup
1. Install dependencies
pip install streamlit langchain langchain-community python-dotenv

2. Install and run Ollama
ollama pull gemma3:1b
ollama serve

3. Create .env file
LANGCHAIN_API_KEY=your_langsmith_key   # optional
LANGCHAIN_PROJECT=streamlit-chatbot

### Run the app
streamlit run app.py


Open the browser at:

http://localhost:8501