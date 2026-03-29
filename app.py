import streamlit as st
from openai import OpenAI

# --- CONFIGURATION (Set by you) ---
MY_OPENAI_KEY = "your-api-key-here"
SYSTEM_INSTRUCTIONS = """
You are a specialized assistant. 
1. Only answer questions about [Your Topic].
2. Always respond in a bulleted list.
3. Use a professional yet friendly tone.
4. If asked about something else, say 'I am not programmed for that.'
"""

# Initialize OpenAI Client
client = OpenAI(api_key=MY_OPENAI_KEY)

st.title("My Custom Web AI")
st.write("Ask me anything within my specific guidelines!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_INSTRUCTIONS}]

# Display chat history
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# User input
if prompt := st.chat_input("What is your question?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=st.session_state.messages
        )
        answer = response.choices[0].message.content
        st.markdown(answer)
    
    st.session_state.messages.append({"role": "assistant", "content": answer})
