
import streamlit as st
import requests

# --------------------------------------------------
# 1. BASIC CONFIGURATION
# --------------------------------------------------

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Python AI Tutor",
    page_icon="🐍",
    layout="wide"
)

st.title("🐍 Python AI Tutor")
st.caption("Your personal Python programming assistant")


# --------------------------------------------------
# 2. SESSION STATE
# --------------------------------------------------

if "thread_id" not in st.session_state:
    st.session_state.thread_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_thread" not in st.session_state:
    st.session_state.selected_thread = None


# --------------------------------------------------
# 3. API FUNCTIONS
# --------------------------------------------------

def create_conversation():

    response = requests.post(
        f"{API_URL}/conversations",
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    return data["thread_id"]


def get_conversations():

    response = requests.get(
        f"{API_URL}/conversation",
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    return data.get("conversation", [])


def get_conversation_history(thread_id):

    response = requests.get(
        f"{API_URL}/conversation/{thread_id}",
        timeout=30
    )

    if response.status_code == 404:
        return []

    response.raise_for_status()

    data = response.json()

    return data.get("messages", [])


def delete_conversation(thread_id):

    response = requests.delete(
        f"{API_URL}/conversation/{thread_id}",
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def stream_response(question, thread_id):

    response = requests.post(
        f"{API_URL}/talk",
        json={
            "question": question,
            "thread_id": thread_id
        },
        stream=True,
        timeout=(10, 300)
    )

    response.raise_for_status()

    response.encoding = "utf-8"

    for chunk in response.iter_content(
        chunk_size=None,
        decode_unicode=True
    ):

        if chunk:
            yield chunk


# --------------------------------------------------
# 4. CREATE FIRST CONVERSATION
# --------------------------------------------------

if st.session_state.thread_id is None:

    try:

        new_thread_id = create_conversation()

        st.session_state.thread_id = new_thread_id
        st.session_state.selected_thread = new_thread_id
        st.session_state.messages = []

    except requests.RequestException as e:

        st.error(f"Backend connection error: {e}")
        st.stop()


# --------------------------------------------------
# 5. SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("💬 Chat History")

    # New Chat Button
    if st.button("➕ New Chat", use_container_width=True):

        try:

            new_thread_id = create_conversation()

            # Set the new conversation as current
            st.session_state.thread_id = new_thread_id

            # Clear old messages from the screen
            st.session_state.messages = []

            # IMPORTANT:
            # Update selectbox state before creating the widget
            st.session_state.selected_thread = new_thread_id

            st.rerun()

        except requests.RequestException as e:

            st.error(f"Unable to create chat: {e}")


    st.divider()

    # Get all conversations from backend
    try:

        conversations = get_conversations()

    except requests.RequestException as e:

        st.error(f"Unable to load conversations: {e}")
        conversations = []


    # Extract thread IDs
    thread_options = []

    for conversation in conversations:

        if isinstance(conversation, str):
            thread_options.append(conversation)

        elif isinstance(conversation, dict):
            thread_id = conversation.get("thread_id")

            if thread_id:
                thread_options.append(thread_id)


    # Include current conversation even if it has no checkpoint yet
    current_thread = st.session_state.thread_id

    if current_thread not in thread_options:
        thread_options.insert(0, current_thread)


    # Make sure selected thread exists in options
    if st.session_state.selected_thread not in thread_options:
        st.session_state.selected_thread = current_thread


    # Conversation selector
    selected_thread = st.selectbox(
        "Your conversations",
        options=thread_options,
        format_func=lambda x: f"Chat {x[:8]}",
        key="selected_thread"
    )


    # Load another conversation when selected
    if selected_thread != st.session_state.thread_id:

        try:

            history = get_conversation_history(selected_thread)

            st.session_state.thread_id = selected_thread
            st.session_state.messages = history

            st.rerun()

        except requests.RequestException as e:

            st.error(f"Unable to open conversation: {e}")


    st.divider()

    st.caption("Current Conversation ID")

    st.code(st.session_state.thread_id)


    # Delete current conversation
    if st.button("🗑️ Delete Current Chat", use_container_width=True):

        try:

            delete_conversation(st.session_state.thread_id)

            # Create a fresh conversation after deletion
            new_thread_id = create_conversation()

            st.session_state.thread_id = new_thread_id
            st.session_state.selected_thread = new_thread_id
            st.session_state.messages = []

            st.rerun()

        except requests.RequestException as e:

            st.error(f"Unable to delete chat: {e}")


# --------------------------------------------------
# 6. DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    role = message["role"]

    # Convert LangChain roles to Streamlit roles
    if role == "human":
        role = "user"

    elif role == "ai":
        role = "assistant"

    if role not in ["user", "assistant"]:
        continue

    with st.chat_message(role):

        st.markdown(message["content"])


# --------------------------------------------------
# 7. CHAT INPUT
# --------------------------------------------------

question = st.chat_input("Ask your Python question...")

if question:

    # Display user message
    with st.chat_message("user"):

        st.markdown(question)

    # Save user message locally
    st.session_state.messages.append({
        "role": "human",
        "content": question
    })


    # Generate assistant response
    with st.chat_message("assistant"):

        response_placeholder = st.empty()

        full_response = ""

        try:

            for chunk in stream_response(
                question,
                st.session_state.thread_id
            ):

                full_response += chunk

                response_placeholder.markdown(
                    full_response + "▌"
                )


            # Display final response
            response_placeholder.markdown(full_response)

            # Save assistant response locally
            st.session_state.messages.append({
                "role": "ai",
                "content": full_response
            })


        except requests.RequestException as e:

            response_placeholder.error(
                f"Backend error: {e}"
            )

