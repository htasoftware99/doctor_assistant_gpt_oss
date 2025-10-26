import os
from typing import Dict
from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

app = FastAPI(title = "Doctor Assistant API")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7,
    groq_api_key=groq_api_key
)

user_memories: Dict[str, ConversationBufferMemory] = {}

class ChatRequest(BaseModel): 
    name: str
    age: int
    message: str

class ChatResponse(BaseModel): 
    response: str

@app.post("/chat", response_model = ChatResponse)
async def chat_with_doctor(request: ChatRequest):
    try:
        if request.name not in user_memories:
            user_memories[request.name] = ConversationBufferMemory(return_messages=True)
    
        memory = user_memories[request.name]

        if len(memory.chat_memory.messages) == 0:
            intro = (
                f"You are a medical assistant. The patient’s name is {request.name}, and they are {request.age} years old. "
                "They want to talk about their health concerns. "
                "Give polite, careful, and age-appropriate advice. Address them by their name."
            )
            memory.chat_memory.add_user_message(intro)
        
        conversation = ConversationChain(llm = llm, memory = memory, verbose = False)
        reply = conversation.predict(input = request.message)

        print(f"\n Memory: ")
        for idx, m in enumerate(memory.chat_memory.messages, start = 1):
            print(f"{idx:02d}. {m.type.upper()}: {m.content}")
        print("------------------------------------------------------------")

        return ChatResponse(response = reply)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# uvicorn doctor_assistant_api:app --reload