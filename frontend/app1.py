import streamlit as st
import requests
import time

st.set_page_config(page_title="AI Infrastructure Agent", page_icon="https://icons8.com", layout="wide")
st.title("🖥️ Intellijent Java DevOps Agent")

SPRING_BOOT_URL = "http://localhost:8080/api/chat"

# Side Bar to show real time metrics
with st.sidebar:
    st.header("⚡ Realtime server stats")
    cpu_metric = st.metric(label="Agent Status", value="Connected ✅")
    st.write("Ask the agent to check actual statistics using live tool execution")

# Set the layout columns
chat_col, info_col = st.columns([2,1])

with info_col:
    with st.container(border=True):
        st.subheader("💡 Example Agent Commands")
        st.info("Try typing these instructions preciesly")
        st.markdown("- *'Hey, is the server running hot right now? Check the CPU load.'*")
        st.markdown("- *'How many gigabytes of space do I have left in my root folder C:/ or /?'*")
        
with chat_col:
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
        
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])
        
    if prompt := st.chat_input("Command your Infrastructure...."):
        st.session_state.messages.append({"role":"user", "content": prompt})
        st.chat_message("User").write(prompt)
        
        
        with st.chat_message("assistant"):
            with st.spinner("Executing Server side Tools"):
                try:
                    response = requests.post(SPRING_BOOT_URL, json = {"message": prompt})
                    reply = response.json().get("reply", "No response text")
                    st.markdown(reply)
                    st.session_state.messages.append({"role": "assistant", "content":reply})
                    
                
                except Exception as e:
                    st.error("Could not communicate to the spring boot server, something goes wrong")