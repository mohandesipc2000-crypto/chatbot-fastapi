import os
import sqlite3
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from groq import Groq

load_dotenv()

app = FastAPI(title="Chatbot API")
app.mount("/static", StaticFiles(directory="static"), name="static")

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")

# --- دیتابیس ---
DB_PATH = "chat.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def save_message(role: str, content: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO chat_history (role, content) VALUES (?, ?)",
        (role, content),
    )
    conn.commit()
    conn.close()


def get_recent_messages(limit: int = 5):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role, content FROM chat_history ORDER BY id DESC LIMIT ?",
        (limit,),
    )
    rows = cursor.fetchall()
    conn.close()
    # برگرداندن به ترتیب قدیمی به جدید
    return [{"role": r, "content": c} for r, c in reversed(rows)]


init_db()


# --- مدل‌ها ---
class ChatRequest(BaseModel):
    message: str


# --- Endpointها ---
@app.get("/")
def serve_ui():
    return FileResponse("static/index.html")


@app.get("/about")
def read_about():
    return {"name": "Amir", "role": "AI Backend Engineer"}


@app.get("/contact")
def contact_us():
    return {"email": "test@example.com", "phone": "123456789"}


@app.post("/chat")
def chat(req: ChatRequest):
    # ۱. پیام کاربر رو ذخیره کن
    save_message("user", req.message)

    # ۲. ۵ پیام آخر رو بخون
    history = get_recent_messages(limit=5)

    # ۳. به مدل بفرست
    response = client.chat.completions.create(
        model=MODEL,
        messages=history,
    )
    reply = response.choices[0].message.content

    # ۴. جواب مدل رو هم ذخیره کن
    save_message("assistant", reply)

    return {"reply": reply}


@app.get("/history")
def get_history():
    """برای دیباگ: کل تاریخچه رو برگردون"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT role, content, created_at FROM chat_history ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    return [{"role": r, "content": c, "time": t} for r, c, t in rows]