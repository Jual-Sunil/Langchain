from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
langsmith_key = os.getenv("LANGSMITH_API_KEY")
mistral_key = os.getenv("MISTRAL_API_KEY")

#Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please respond to the user's queries"),
        ("user","Question: {question}")
    ]
)

#streamlit framework
st.title("Langchain chatbot with mistral")
input_text = st.text_input("Search the topic you want")

#ollama LLM
llm = ChatMistralAI(model="mistral-tiny")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({'question': input_text}))