import streamlit as st
from backend import get_ai_response

st.set_page_config(page_title="AI Study Buddy", page_icon="🎓", layout="wide")

st.title("🎓 Study Buddy")
st.write("""
        Explain topics, summarize notes, and generate quizzes or flashcards instantly using AI!. 
        Everything you need in a single platform.Gently opening the door to understanding.
        """)

# Sidebar mode selection
mode = st.sidebar.radio(
    "Choose a task:",
    ["Explain Topic", "Summarize Notes", "Generate Quiz", "Create Flashcards"]
)

# Input area
user_input = st.text_area("Enter your topic or notes below:", height=200)

# Button
if st.button("Generate"):
    with st.spinner("Thinking..."):
        response = get_ai_response(mode, user_input)
        st.subheader("🧩 Result")
        st.write(response)

st.markdown("---")
