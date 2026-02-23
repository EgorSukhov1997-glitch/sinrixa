from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# разрешаем frontend доступ
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    message: str

@app.get("/")
def root():
    return {"status": "SYNRIXA running"}

def synrixa_brain(text):
    return f"SYNRIXA AI: I understand '{text}'. I am learning."

@app.post("/chat")
def chat(msg: Message):
    answer = synrixa_brain(msg.message)

    return {
        "response": answer
    }

