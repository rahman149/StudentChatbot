import streamlit as st

# Title
st.title("🎓 Student Chatbot")

# Chat history
if "history" not in st.session_state:
    st.session_state.history = []

# User input
user_input = st.text_input("You:", "")

# Simple rule-based responses
def get_response(message):
    message = message.lower()
    if "hello" in message:
        return "Hi there! How’s studying going? 📚"
    elif "tired" in message:
        return "Don't give up! Take a short break and get back to it 💪"
    elif "bye" in message:
        return "Goodbye! Keep up the great work! 🌟"
    else:
        return "Tell me more! 😊"

# When user enters a message
if user_input:
    response = get_response(user_input)
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Bot", response))

# Display chat history
for sender, message in st.session_state.history:
    if sender == "You":
        st.markdown(f"**{sender}:** {message}")
    else:
        st.markdown(f"**{sender}:** {message}")
        
