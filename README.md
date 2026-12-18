# 🐍 Python AI Tutor – AI Chatbot

An AI-powered Python learning assistant built using **FastAPI, LangChain, LangGraph, Groq, and Streamlit**.

Python AI Tutor helps users learn Python by asking programming-related questions and receiving AI-generated responses in real time. It supports multiple conversations, chat history, and streaming responses.

## 🚀 Features

### 1. AI-Powered Chatbot
- Answers Python programming questions.
- Uses Groq LLM through LangChain.
- Custom system prompt to behave like a Python programming tutor.

### 2. Multiple Conversations
- Create new conversations.
- Each conversation gets a unique UUID (`thread_id`).
- Maintain separate chat histories for different conversations.
- Switch between previous conversations.

### 3. Conversation Memory
- Uses LangGraph checkpointing to maintain conversation state.
- Uses `thread_id` to identify individual conversations.
- Previous messages are available when continuing an existing conversation.

### 4. Streaming Responses
- AI responses are displayed progressively instead of waiting for the complete response.
- Uses asynchronous streaming with LangGraph's `astream()`.
- FastAPI `StreamingResponse` sends generated chunks to the frontend.

### 5. Chat History
- View previous conversations.
- Load messages from an existing conversation.
- Continue an existing conversation.

### 6. Reset / Delete Chat
- Delete the current conversation.
- Start a fresh conversation with a new thread ID.

### 7. Streamlit Frontend
- Simple and beginner-friendly chat interface.
- Sidebar for conversation history.
- New Chat button.
- Delete Current Chat button.
- Real-time streaming response display.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Building REST APIs |
| LangChain | LLM integration |
| LangGraph | Conversation workflow and state management |
| Groq | LLM inference |
| Streamlit | Frontend interface |
| Pydantic | Request and response validation |
| Uvicorn | Running the FastAPI server |
| UUID | Unique conversation identification |

## 🏗️ Project Architecture

```text
                 User
                  |
                  v
          Streamlit Frontend
                  |
                  v
             FastAPI
                  |
                  v
          Chat API Endpoint
                  |
                  v
             LangGraph
                  |
                  v
           Chat Node
                  |
                  v
          LangChain + Groq
                  |
                  v
           AI Response
                  |
                  v
         Streaming Response
                  |
                  v
          Streamlit UI
```

## 📂 Project Structure

```text
Python-AI-Tutor/
│
├
├────main.py
│   
├──── chat.py
│   
├────.env
├
├──── frontend.py
│
├── README.md
│
└── .gitignore
```

*Adjust the folder structure above if your actual project uses a different arrangement.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd Python-AI-Tutor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

### 5. Run the FastAPI Backend

Open a terminal in the backend directory:

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the Streamlit Frontend

Open another terminal:

```bash
streamlit run frontend.py
```

Frontend URL:

```text
http://localhost:8501
```

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check whether the API is running |
| POST | `/conversations` | Create a new conversation |
| POST | `/talk` | Send a question and receive a streamed response |
| GET | `/conversation` | Get all conversations |
| GET | `/conversation/{thread_id}` | Get a conversation's history |
| DELETE | `/conversation/{thread_id}` | Delete a conversation |

## 🧠 How Conversation Memory Works

Each conversation has a unique `thread_id`.

Example:

```text
Conversation 1
thread_id = abc-123
    |
    ├── User: What is Python?
    ├── AI: Python is a programming language.
    └── User: Explain its features.

Conversation 2
thread_id = xyz-456
    |
    ├── User: What is a list?
    └── AI: A list is a collection in Python.
```

LangGraph uses the `thread_id` to maintain separate conversation states through checkpointing.

## 🖼️ Screenshots

Add your project screenshots inside an `images` folder.

Recommended folder structure:

```text
Python-AI-Tutor/
│
├── images/
│   ├── home.png
│   ├── api_docs.png
│   ├── all_chat.png
│   
```

### 1. Application Home Page

![Application Home Page](images/home.png)

### 3. Conversation History

![Conversation History](images/all_chat.png)

### 4. FastAPI Documentation

![FastAPI Documentation](images/api_docs.png)


## 🔮 Future Improvements

- [ ] Persistent conversation storage using SQLite checkpointing.
- [ ] User authentication and authorization.
- [ ] Support for uploading Python files.
- [ ] Code explanation and debugging features.
- [ ] Syntax-highlighted code responses.
- [ ] Export conversation history.
- [ ] Voice-based interaction.
- [ ] Deploy the application online.

## 👨‍💻 Author

**Ayush Yadav**

Python | FastAPI | LangChain | LangGraph | Generative AI

---

⭐ If you find this project useful, consider giving it a star!