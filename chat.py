from langchain_groq import ChatGroq
from langgraph.graph import MessagesState, START, END, StateGraph
from dotenv import load_dotenv
from typing import Annotated
from langchain_core.messages import HumanMessage, SystemMessage, AIMessageChunk
from langgraph.checkpoint.memory import MemorySaver

import uuid


load_dotenv()
#lmm initialize

llm=ChatGroq(model="openai/gpt-oss-20b",temperature=0.2)

#Define Graph State
'''class chatstate(TypedDict):
    question:str
    answer:str '''

#System prompt - Its tell to model how to approch to question(who you are and what you do.).
system_prompt= """
You are a helpful Python programming teacher.

Your responsibilities:
1. Explain Python concepts in simple language.
2. Provide practical code examples.
3. Explain code line by line when required.
4. Keep answers beginner-friendly.
5. If the user asks a programming question,
   provide a clear explanation.
6. If the question is unrelated to programming,
   politely guide the user toward programming topics.
"""

#chatNode

def chat_node(state: MessagesState):

    messages=[SystemMessage(content=system_prompt)] + state["messages"]
    response=llm.invoke(messages)

    return{
        "messages":[response]
    }

#create stateGraph
graph=StateGraph(MessagesState)

#node
graph.add_node("chat", chat_node)

#edge
graph.add_edge(START,"chat")
graph.add_edge("chat", END)

#Create Memory
memory=MemorySaver()

workflow=graph.compile(checkpointer=memory)

'''def get_answer(question:str, thread_id:str):
    response=workflow.invoke({
            "messages": [HumanMessage(content=question)]
        },
        config={
                "configurable":
                {
                    "thread_id":thread_id
                }
        }
        )

    return response["messages"][-1].content'''

async def get_response(question:str,thread_id:str):
    config={
        "configurable":{
            "thread_id": thread_id
        }
    }

    input_data={
        "messages":[
            HumanMessage(content=question)
        ]
    }

    async for message_chunk, metadata in workflow.astream(
        input_data,
        config=config,
        stream_mode="messages"
    ):

        # Only stream chatbot node output
        if metadata["langgraph_node"] == "chat":

            # Ignore non-AI messages
            if isinstance(message_chunk,AIMessageChunk):

                if message_chunk.content:
                    yield message_chunk.content



#Reset fuction
def reset_chat(thread_id:str):

    memory.delete_thread(thread_id)

    return{
        "message": "Chat history is deleted successfully",
        "thread_id": thread_id
    }


