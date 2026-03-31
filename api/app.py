from fastapi import FastAPI
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
import uvicorn
import os
from langchain_community.llms import Ollama
from dotenv import load_dotenv, find_dotenv

# Find the .env file in the parent directory and load it
load_dotenv()

os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGCHAIN_TRACING_V2'] = 'true'
os.environ['LANGCHAIN_PROJECT'] = 'Langchain Chatbot'



os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

app = FastAPI(
    title="Langchain Server",
    version="1.0",
    description="Langchain Server for Langchain Chatbot"
)

model = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

add_routes(
    app,
    model,
    path="/chat"
)

llm = Ollama(model="tinyllama")

prompt1 = ChatPromptTemplate.from_template("Write me a essay about {topic} with 100 words")
prompt2 = ChatPromptTemplate.from_template("Write me a poem on this {topic} for a 5 year child")

add_routes(
    app,
    prompt1 | model,
    path="/essay"
)

add_routes(
    app,
    prompt2| llm,
    path="/poem"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)

