import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq

load_dotenv()

app = FastAPI(title="Chatbot API")
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def read_root():
    return {"message": "سلام! این اولین API من است."}


@app.get("/about")
def read_about():
    return {"name": "Amir", "role": "AI Backend Engineer"}


@app.get("/contact")
def contact_us():
    return {"email": "test@example.com", "phone": "123456789"}


@app.post("/chat")
def chat(req: ChatRequest):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": req.message}],
    )
    return {"reply": response.choices[0].message.content}