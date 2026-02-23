import streamlit as st
import ollama
import base64
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Mental Health Support Agent By Arin", layout="wide")

# ---------------- BACKGROUND IMAGE ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(BASE_DIR, "background.png")

def get_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

bin_str = get_base64(image_path)

st.markdown(f"""
    <style>
        .stApp {{
            background-image: url("data:image/png;base64,{bin_str}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        .chat-box {{
            background-color: rgba(255, 255, 255, 0.85);
            padding: 15px;
            border-radius: 15px;
            margin-bottom: 10px;
            color: black;
        }}
    </style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

# ---------------- SYSTEM PROMPT ----------------
SYSTEM_PROMPT = {
    "role": "system",
    "content": "You are a compassionate and supportive mental health assistant. "
               "Provide empathetic and calm responses. Do not give medical diagnosis."
}

# ---------------- RESPONSE FUNCTION ----------------
def generate_response(user_input):
    st.session_state.conversation_history.append(
        {"role": "user", "content": user_input}
    )

    messages = [SYSTEM_PROMPT] + st.session_state.conversation_history[-6:]

    response = ollama.chat(
        model="phi3:mini",
        messages=messages,
        options={"temperature": 0.7}
    )

    ai_response = response["message"]["content"]

    st.session_state.conversation_history.append(
        {"role": "assistant", "content": ai_response}
    )

    return ai_response

# ---------------- AFFIRMATION ----------------
def generate_affirmation():
    prompt = "Give a short, powerful positive affirmation."
    response = ollama.chat(
        model="phi3:mini",
        messages=[SYSTEM_PROMPT, {"role": "user", "content": prompt}]
    )
    return response["message"]["content"]

# ---------------- MEDITATION ----------------
def generate_meditation():
    prompt = "Provide a short calming guided meditation script."
    response = ollama.chat(
        model="phi3:mini",
        messages=[SYSTEM_PROMPT, {"role": "user", "content": prompt}]
    )
    return response["message"]["content"]

# ---------------- UI ----------------
st.markdown(
    """
    <h1 style='text-align: center; 
               color: black; 
               font-size: 50px;
               font-weight: bold;'>
        🧠 Mental Health Support Agent By Arin
    </h1>
    """,
    unsafe_allow_html=True
)

# Display Chat History
for msg in st.session_state.conversation_history:
    role = "🧑 You" if msg["role"] == "user" else "🤖 AI"
    st.markdown(
        f'<div class="chat-box"><b>{role}:</b><br>{msg["content"]}</div>',
        unsafe_allow_html=True
    )

# ---------------- CHAT INPUT (FORM BASED - NO DUPLICATE ERROR) ----------------
with st.form("chat_form"):
    user_message = st.text_input("How are you feeling today?", key="chat_input")
    submit = st.form_submit_button("Send")

if submit and user_message:
    with st.spinner("AI is thinking..."):
        generate_response(user_message)
    st.rerun()

# ---------------- BUTTONS ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("✨ Positive Affirmation", key="affirm_btn"):
        affirmation = generate_affirmation()
        st.markdown(
            f'<div class="chat-box"><b>Affirmation:</b><br>{affirmation}</div>',
            unsafe_allow_html=True
        )

with col2:
    if st.button("🧘 Guided Meditation", key="meditation_btn"):
        meditation = generate_meditation()
        st.markdown(
            f'<div class="chat-box"><b>Guided Meditation:</b><br>{meditation}</div>',
            unsafe_allow_html=True
        )