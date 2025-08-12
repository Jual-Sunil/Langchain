import requests
import streamlit as st

def get_mistral_response(input_text):
    response = requests.post("http://127.0.0.1:8000/essay/invoke",
                             json={'input':{'topic':input_text}})
    return response.json()['output']['content']

def get_cohere_response(input_text):
    response = requests.post("http://127.0.0.1:8000/poem/invoke",
                             json={'input':{'topic':input_text}})
    return response.json()['output']['content']


st.title("Question routing based on context!")
input_text = st.text_input("Write an essay on:")
input_text1 = st.text_input("Write a poem on:")

if input_text:
    st.write(get_mistral_response(input_text))

if input_text1:
    st.write(get_cohere_response(input_text1))