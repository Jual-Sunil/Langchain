import os
from dotenv import load_dotenv
from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from langchain_cohere import ChatCohere
from langserve import add_routes

load_dotenv()
mistral_api_key = os.getenv("MISTRAL_API_KEY")
langsmith_api_key = os.getenv("LANGSMITH_API_KEY")
cohere_api_key = os.getenv("COHERE_API_KEY")

mistral = ChatMistralAI(model="mistral-tiny")
cohere = ChatCohere(model="command-r")

mistral_prompt = ChatPromptTemplate.from_template("Write me an essay about {topic} of around 100 words.")
cohere_prompt = ChatPromptTemplate.from_template("Write me a poem about {topic}.")

app = FastAPI(title="LC with FastAPI",
              version=1.0,
              description="Learning langchain and fastapi integration")

add_routes(
    app,
    mistral_prompt | mistral,
    path="/essay"
)

add_routes(
    app,
    cohere_prompt | cohere,
    path="/poem"
)