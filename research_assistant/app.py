import sys
from  pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st
from shared.logger import StepLogger
from shared.agent_loop import run_agent
from shared.ui import render_log_panel
from research_assistant.tools import TOOL_SCHEMAS, TOOL_FUNCTIONS

SYSTEM=( "You are research assistant. Search the web, read pages when needed,"
        "then write a short answe and list the urls you used as sources."
         "Do no invent facts: only use what the tools returned")

st.set_page_config(page_title="Research Assistant", layout="wide")

st.title("🔎Research Assistant")

if "logger" not in st.session_state:
  st.session_state.logger=StepLogger()
if "messages" not in st.session_state:
  st.session_state.messages=[]

logger= st.session_state.logger

with st.sidebar:
  st.header("Settings")
  max_iterations=st.slider("Max agent steps",1,10,6)
  if st.button("clear chat and logs"):
    st.session_state.messages =[]
    logger.clear()
    st.rerun()
    
question = st.chat_input("Ask a research question")

if question:
  st.session_state.messages.append({"role":"user","content":question})
  logger.clear()
  with st.spinner("Researching.."):
    try:
        answer = run_agent(question, SYSTEM, TOOL_SCHEMAS, TOOL_FUNCTIONS,logger, max_iterations=max_iterations)
    except Exception as e:
      logger.log("error",str(e))
      answer = f"Something went wrong: {e}"
    st.session_state.messages.append({"role": "assistant", "content": answer})

col_chat, col_logs = st.columns([3, 2])

with col_chat:
    st.subheader("Chat")
    if not st.session_state.messages:
        st.info("Ask a question and watch the agent search and read pages on the right.")
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

with col_logs:
    render_log_panel(logger)


