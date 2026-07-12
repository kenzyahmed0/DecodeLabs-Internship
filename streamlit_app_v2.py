import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time

# ==========================
# Load API Key
# ==========================
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

# ==========================
# Page Config
# ==========================
st.set_page_config(
    page_title="AI Chatbot with Memory",
    page_icon="🤖",
    layout="wide"
)

# ==========================
# Session Memory
# ==========================
if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================
# CSS
# ==========================
st.markdown("""
<style>

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

.stApp{

background: linear-gradient(
135deg,
#0F172A,
#1E3A8A,
#312E81
);

color:white;

}

/* title */

.title{

font-size:55px;

font-weight:bold;

text-align:center;

color:white;

margin-bottom:0px;

}

/* subtitle */

.subtitle{

font-size:20px;

text-align:center;

color:#CBD5E1;

margin-bottom:30px;

}

/* sidebar */

section[data-testid="stSidebar"]{

background:#111827;

}

/* buttons */

.stButton>button{

width:100%;

border-radius:12px;

background:#7C3AED;

color:white;

font-weight:bold;

border:none;

}

.stButton>button:hover{

background:#8B5CF6;

}

/* footer */

.footer{

text-align:center;

color:#CBD5E1;

margin-top:30px;

}

</style>

""", unsafe_allow_html=True)

# ==========================
# Header
# ==========================
st.markdown(
"""
<div class="title">
🤖 AI Chatbot with Memory
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div class="subtitle">
Powered by OpenRouter • Tencent Hy3
</div>
""",
unsafe_allow_html=True
)

# ==========================
# Sidebar
# ==========================

with st.sidebar:

    st.title("🚀 Dashboard")

    st.write("### AI Chatbot Status")

    st.success("✅ Connected to OpenRouter")

    st.success("✅ Memory Enabled")

    st.success("✅ Streamlit UI")

    st.divider()

    total_messages = len(st.session_state.messages)

    user_messages = len(
        [
            msg
            for msg in st.session_state.messages
            if msg["role"] == "user"
        ]
    )

    assistant_messages = len(
        [
            msg
            for msg in st.session_state.messages
            if msg["role"] == "assistant"
        ]
    )

    st.metric("💬 Total", total_messages)

    st.metric("👤 User", user_messages)

    st.metric("🤖 AI", assistant_messages)

    st.divider()

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    chat_history = ""

    for message in st.session_state.messages:

        role = message["role"].capitalize()

        content = message["content"]

        chat_history += f"{role}: {content}\n\n"

    st.download_button(
        label="📥 Download Chat",
        data=chat_history,
        file_name="conversation.txt",
        mime="text/plain"
    )

    st.divider()

    st.info(
        """
🧠 This chatbot remembers
everything during the current session.
"""
    )

    st.markdown("---")

    st.caption("❤️ Built by Kenzy Fathy")

# ==========================
# Welcome Screen
# ==========================

if len(st.session_state.messages) == 0:

    st.info(
        """
👋 Welcome!

This chatbot uses:

- 🤖 OpenRouter API
- 🧠 Session Memory
- 💬 Conversation History

Start chatting below.
"""
    )

# ==========================
# Display Previous Messages
# ==========================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])
        
        
# ==========================
# Chat Input
# ==========================

prompt = st.chat_input("💬 Type your message...")

if prompt:

    # عرض رسالة المستخدم
    with st.chat_message("user", avatar="👩"):
        st.markdown(prompt)

    # حفظها في الذاكرة
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    try:

        # مؤشر انتظار
        with st.spinner("🤖 AI is thinking..."):

            response = client.chat.completions.create(
                model="tencent/hy3:free",
                messages=st.session_state.messages
            )

        reply = response.choices[0].message.content

        # لو الرد فاضي
        if not reply:
            reply = "Sorry, I couldn't generate a response."

        # كتابة الرد تدريجيًا
        with st.chat_message("assistant", avatar="🤖"):

            placeholder = st.empty()

            full_response = ""

            for word in reply.split():

                full_response += word + " "

                placeholder.markdown(full_response + "▌")

                time.sleep(0.02)

            placeholder.markdown(full_response)

        # حفظ رد الـ AI
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": full_response
            }
        )

    except Exception as e:

        st.error("❌ Error while communicating with the AI model.")

        st.code(str(e))
        
