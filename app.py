from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


import streamlit as st


llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0.3
)

# response = llm.invoke("What is Artificial Intelligence?")
# print(response.content)

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="AskBuddy - AI QnA Bot",
    page_icon="🤖",
    layout="centered"
)
    
st.title("🤖 AskBuddy - AI QnA Bot")
st.markdown("My QnA bot with langchain and Google Gemini !")


if "messages" not in st.session_state:
    st.session_state.messages=[]
    
if "history" not in st.session_state:
    st.session_state.history = []
    
for message in st.session_state.messages:
    role=message["role"]
    content=message["content"]
    st.chat_message(role).markdown(content)

query=st.chat_input("Ask Anything ?")
if query:
    # EXIT CONDITION
    if query.lower() in ["exit", "quit", "bye"]:
        st.chat_message("ai").markdown("👋 **Good Bye!**")
        st.session_state.messages.append(
            {"role": "ai", "content": "Good Bye!"}
        )
    else:
        # USER MESSAGE
        st.session_state.messages.append({"role": "user", "content": query})
        st.chat_message("user").markdown(query)

        # user response to HISTORY
        st.session_state.history.append(
            {"role": "user", "content": query}
        )
        # AI RESPONSE
        res = llm.invoke(st.session_state.history)
        
        #AI response to history
        st.session_state.history.append(
            {"role": "ai", "content": res.content}
        )
        st.chat_message("ai").markdown(res.content)

        # STORE CHAT
        st.session_state.messages.append(
            {"role": "ai", "content": res.content}
        )