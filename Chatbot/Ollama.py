from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
import os
from dotenv import load_dotenv, find_dotenv

# Find the .env file in the parent directory and load it
load_dotenv(find_dotenv())

#enviroment variables calling
if os.getenv("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

if os.getenv("LANGCHAIN_API_KEY"):
    os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_PROJECT"] = "Langchain Chatbot"

#creating chatbot

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant please provide response to the queries"),
        ("user", "question: {question}")
    ]
)

st.title("Langchain Chatbot with Ollama (Llama 3)")

input_text = st.text_input("Ask a question")


#LLM call
llm = Ollama(model="tinyllama")
output_parser = StrOutputParser()

# chain
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question": input_text}))