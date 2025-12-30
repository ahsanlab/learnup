from flask import Flask, render_template, request
import urllib.parse
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


WHATSAPP_NUMBER = "96569091191"

@app.route("/")
def home():
    return render_template("index1.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data.get("message", "")
    session = data.get("session", {})

    step = session.get("step", "start")
    reply = ""

    if step == "start":
        reply = "Hello! 👋 I provide online tuition for Class 6–10 and Python basics. What is the student’s name?"
        session["step"] = "ask_name"

    elif step == "ask_name":
        session["name"] = msg
        reply = "Great! Which class is the student in?"
        session["step"] = "ask_class"

    elif step == "ask_class":
        session["class"] = msg
        reply = "Which subject are you interested in?"
        session["step"] = "ask_subject"

    elif step == "ask_subject":
        session["subject"] = msg

        message_text = (
            f"Name: {session['name']}\n"
            f"Class: {session['class']}\n"
            f"Subject: {session['subject']}"
        )

        encoded = urllib.parse.quote(message_text)
        whatsapp_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={encoded}"

        reply = (
            "Thank you! 😊<br>"
            "Click below to contact on WhatsApp:<br><br>"
            f"<a href='{whatsapp_url}' target='_blank' class='whatsapp-btn'>Message on WhatsApp</a>"
        )

        session = {}

    return {"reply": reply, "session": session}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
