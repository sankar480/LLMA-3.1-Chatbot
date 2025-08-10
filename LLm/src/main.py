import streamlit as st 
import os 
import json 
from groq import Groq


## stream page configuration 
st.set_page_config(
    page_title="LLMA 3.1 chatbot",
    layout="centered"
)

working_dir = os.path.dirname(os.path.abspath(__file__))
config_data = json.load(open(f"{working_dir}/config.json"))

GROQ_API_KEY = config_data['GROQ_API_KEY']

## save the api the to env variable 
os.environ['GROQ_API_KEY'] = GROQ_API_KEY

client = Groq()

if "chat_history" not  in st.session_state:
    st.session_state.chat_history = []


# streamlit page title 

st.title("LLMA 3.1 Chatbot")


# display chat history 
# 
for message in st.session_state.chat_history:
    with st.chat_message(message['role']):
        st.markdown(message["content"])

## input filed for the user message 

user_prompt = st.chat_input("Ask anything!")

if user_prompt:
    st.chat_message('user').markdown(user_prompt)
    st.session_state.chat_history.append({'role':'user','content':user_prompt})

    # sens user's message to the llm and get the response

    messages = [{
        "role":'system','content':'You are a helpful assistant'

    },* st.session_state.chat_history]

    response = client.chat.completions.create(
        model='llama-3.1-8b-instant',
        messages=messages
    )

    assistant_response = response.choices[0].message.content
    st.session_state.chat_history.append({'role':"assistant",'content': assistant_response})
    
    with st.chat_message('assistant'):
        st.markdown(assistant_response)
