
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
import os, datetime, json

# Configure Gemini
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)
MODEL_NAME = "models/gemini-2.5-pro"


# FastAPI setup
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request schema
class ChatRequest(BaseModel):
    message: str
    code: str = ""

@app.post("/chat")
async def chat(req: ChatRequest):
    try:
        prompt = f"""Here is a code snippet:
{req.code}

Question: {req.message}"""
        response = model.generate_content(prompt)
        result = response.text
        log_chat(req.message, req.code, result)
        return {"reply": result}
    except Exception as e:
        return {"error": str(e)}

# Save history
HISTORY_FILE = "chat_history.json"
def log_chat(question, code, response):
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "question": question,
        "code": code,
        "response": response
    }
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            data = json.load(f)
    else:
        data = []
    data.append(entry)
    with open(HISTORY_FILE, 'w') as f:
        json.dump(data, f, indent=2)
