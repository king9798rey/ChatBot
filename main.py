from fastapi import FastAPI, HTTPException
from pydantic import  BaseModel
from chat import get_response, reset_chat, workflow,memory
from fastapi.responses import StreamingResponse
import uuid

app=FastAPI(title="Chatbo API")

# ------------------------------Request & Response Boday------------------
class ChatRequest(BaseModel):
    question:str
    thread_id:str

#----------------------------APi (Home)checking endpoint-------------------

@app.get("/")
def hello():
    return{"message": "Chatbot API Running"}


#---------------------------------Creating New coverstion---------------
# Create new conversation
@app.post("/conversations")
def create_conversation():

    thread_id = str(uuid.uuid4())

    return {
        "message": "New conversation created",
        "thread_id": thread_id
    }


#---------------------------First Draft of chatting endpoint-----------

'''@app.post("/chat", response_model=ChatResponse)
def talk(data: ChatRequest):
    response=get_answer(question=data.question, thread_id=data.thread_id)

    return{
        "answer": response
    }'''



#-------------------------Present endpoint of talking
@app.post("/talk",)
def chatting(data:ChatRequest):
    return StreamingResponse(
        get_response(
            question=data.question,
            thread_id=data.thread_id

        ), 
        media_type="text/plain"
    )


#-------------------------------Delete Endpoint--------------

@app.delete("/conversation/{thread_id}")
def clear_chat(thread_id:str):

    answer=reset_chat(thread_id)

    return answer



#-----------------------------------------Get conversation history-----

@app.get("/conversation/{thread_id}")
def create_chat(thread_id:str):

    config={"configurable":{"thread_id": thread_id}}

    state=workflow.get_state(config)

    if not state.values:
        raise HTTPException(status_code=404, detail="conversation not found")

    messages=state.values.get("messages",[])

    return{
        "thread_id":thread_id,
        "messages":[
            {
                "role":message.type,
                "content":message.content
            }
            for message in messages
        ]
    }




#-----------------------------Get Coversation list---------------------

@app.get("/conversation")
def get_all_conversation():

    threads=set()

    checkpoints=memory.list(None)

    for checkpoint in checkpoints:
        thread_id=checkpoint.config["configurable"]["thread_id"]
        threads.add(thread_id)

    return{
        "Total conversation":len(threads),
        "conversation":list(threads)
    }