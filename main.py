from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Input format
class Message(BaseModel):
    text: str

def get_response(user_msg):
    user_msg = user_msg.lower()

    # Basic rule-based responses
    if "hello" in user_msg or "hi" in user_msg:
        return "Hello! How can I assist you today?"

    if "your name" in user_msg:
        return "I am a simple chatbot created using FastAPI."

    if "help" in user_msg:
        return "Sure! I can answer basic questions. Try asking: 'What can you do?'"

    if "what can you do" in user_msg:
        return "I can reply to your messages using simple rules. I’m a basic chatbot demo."

    if "bye" in user_msg:
        return "Goodbye! Have a great day 😊"

    # Default response
    return "Sorry, I didn't understand that. Can you rephrase?"

# API Route
@app.post("/chat")
def chat(msg: Message):
    reply = get_response(msg.text)
    return {"user": msg.text, "bot": reply}
