from flask import Flask, render_template, request, redirect, url_for, session
from agent import agent
import uuid
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

@app.route("/")
def home():
    if "thread_id" not in session:
            session['thread_id'] = str(uuid.uuid4())
    if 'messages' not in session:
        session['messages'] = []
    return render_template('chat.html', messages=session['messages'])

@app.route('/send', methods=["POST"])
def send():
    user_message = request.form.get("message", "").strip()
    user_lat = request.form.get("latitude")
    user_lon = request.form.get("longitude")

    if user_lat and user_lon:
        session["user_location"] = {"lat": user_lat, "lon": user_lon}

    if user_message:
        session["messages"].append({"type": "human", "content": user_message})

        response = agent.invoke(
            {"messages": [{"role": "user", "content": user_message}]},
            {"configurable": {"thread_id": session["thread_id"]}}
        )

        raw_content = response["messages"][-1].content
        if isinstance(raw_content, list):
            text_parts = [
                block["text"] for block in raw_content 
                if isinstance(block, dict) and "text" in block
            ]
            ai_response = "".join(text_parts) if text_parts else str(raw_content)
        else:
            ai_response = str(raw_content)

        session["messages"].append({"type": "ai", "content": ai_response})
        session.modified = True

    return redirect(url_for("home"))

@app.route("/clear")
def clear():
    session.clear()
    session["thread_id"] = str(uuid.uuid4())
    session["messages"] = []
    session.modified = True
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)