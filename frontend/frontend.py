
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, project_root)

import streamlit as st
from backend import backend as glib
#Setting the Page Title
st.set_page_config(page_title="Chatbot")
st.title("Chatbot")

#Initialize the memorymethod in backend
if 'memory' not in st.session_state:
    st.session_state.memory=glib.create_memory()

#Initialize the chat history
if 'chat_history' not in st.session_state:
    st.session_state.chat_history=[]

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])

#create a chat input box
input_text = st.chat_input("Chat with your bot over here")

if input_text:
    with st.chat_message("user"):
        st.markdown(input_text)

    st.session_state.chat_history.append({"role":"user", "text":input_text})
    chat_response=glib.get_chat_response(input_text,st.session_state.memory)
   
    with st.chat_message("assistant"):
        st.markdown(chat_response)

    st.session_state.chat_history.append({"role":"assistant", "text":chat_response})
    
                         
                         

