import streamlit as st
import requests

st.title("🤝 Your Personal Assistant")

st.subheader("What can your personal assistant do?")
st.markdown("""
1. Answer questions on various topics  
2. Arrange Calendar events and meetings  
3. Read your emails and send replies  
4. Manage your tasks and to-do lists  
5. Take quick notes  
6. Track expenses and budgeting  
""")

st.subheader("💬 Chat with your assistant")

# session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# show chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# input
user_message = st.chat_input()

if user_message:
    st.session_state.messages.append({"role": "user", "content": user_message})

    with st.chat_message("user"):
        st.markdown(user_message)

    try:
        response = requests.post(
            "http://localhost:5678/webhook/d3a7b3ef-da34-4aa3-b019-5d291912c60f",
            json={"message": user_message},
            timeout=15
        )

        # 🔥 DEBUG (optional)
        print("STATUS:", response.status_code)
        print("RAW RESPONSE:", response.text)

        # ✅ Safe response handling
        if response.headers.get("Content-Type", "").startswith("application/json"):
            data = response.json()

            if isinstance(data, list) and len(data) > 0:
                ai_response = data[0].get("output", "No response")
            elif isinstance(data, dict):
                ai_response = data.get("output", "No response")
            else:
                ai_response = str(data)
        else:
            # if not JSON, just show raw text
            ai_response = response.text if response.text else "⚠️ Empty response from server"

    except Exception as e:
        ai_response = f"⚠️ Error: {str(e)}"

    # show assistant message
    with st.chat_message("assistant"):
        st.markdown(ai_response)

    st.session_state.messages.append({"role": "assistant", "content": ai_response})