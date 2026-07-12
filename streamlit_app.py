import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="AI Chatbot with Memory",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

/* Hide Streamlit menu */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Background */
.stApp{
background:linear-gradient(
135deg,
#0F172A,
#1E1B4B,
#312E81
);
}

/* Main title */
.main-title{
text-align:center;
font-size:52px;
font-weight:bold;
color:white;
margin-bottom:5px;
}

.sub-title{
text-align:center;
font-size:18px;
color:#CBD5E1;
margin-bottom:30px;
}

/* Sidebar */
section[data-testid="stSidebar"]{
background:#111827;
}

/* Chat input */
.stChatInput{
border-radius:20px;
}

/* Buttons */
.stButton>button{
background:#7C3AED;
color:white;
border:none;
border-radius:12px;
padding:10px;
font-weight:bold;
}

.stButton>button:hover{
background:#8B5CF6;
}

/* Footer */
.footer{
text-align:center;
margin-top:30px;
color:#CBD5E1;
font-size:15px;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
"""
<div class="main-title">
🤖 AI Chatbot with Memory
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div class="sub-title">
Powered by OpenRouter • Tencent Hy3
</div>
""",
unsafe_allow_html=True
)

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("🚀 AI Dashboard")

    st.success("DecodeLabs Project 1")

    st.divider()

    user_msgs = len(
        [m for m in st.session_state.messages if m["role"] == "user"]
    )

    bot_msgs = len(
        [m for m in st.session_state.messages if m["role"] == "assistant"]
    )

    st.metric("💬 Total Messages", len(st.session_state.messages))

    st.metric("👤 User", user_msgs)

    st.metric("🤖 AI", bot_msgs)

    st.divider()

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    chat_text = ""

    for msg in st.session_state.messages:

        chat_text += (
            f"{msg['role'].capitalize()}: "
            f"{msg['content']}\n\n"
        )

    st.download_button(
        "📥 Download Chat",
        chat_text,
        file_name="conversation.txt",
    )

    st.divider()

    st.info("🧠 Conversation Memory")

    st.success("✅ OpenRouter Connected")

    st.success("✅ Streamlit")

    st.success("✅ LLM Integration")

    st.success("✅ Session Memory")

    st.divider()

    st.caption("❤️ Built with love by Kenzy Fathy")

# -----------------------------
# Display Previous Messages
# -----------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])
        
# -----------------------------
# Chat Input
# -----------------------------
prompt = st.chat_input("💬 Type your message...")

if prompt:

    # Display user message
    with st.chat_message("user", avatar="👩"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # AI Thinking Animation
    with st.spinner("🤖 AI is thinking..."):

        response = client.chat.completions.create(
            model="tencent/hy3:free",
            messages=st.session_state.messages
        )

    reply = response.choices[0].message.content

    # Display AI message with typing animation
    with st.chat_message("assistant", avatar="🤖"):

        placeholder = st.empty()

        full_text = ""

        for word in reply.split():

            full_text += word + " "

            placeholder.markdown(full_text + "▌")

            time.sleep(0.03)

        placeholder.markdown(full_text)

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": reply
        }
    )
    
