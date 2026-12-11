import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template_string
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL = "openai/gpt-oss-20b"

app = Flask(__name__)

SYSTEM_PROMPT = {
    "role": "system",
    "content": "You are My Chatbot, a helpful assistant. Answer any question clearly.",
}

HTML = """
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My Chatbot</title>
<style>
  body { font-family: system-ui, sans-serif; background:#f4f4f5; margin:0; display:flex; justify-content:center; }
  #app { width:100%; max-width:720px; height:100vh; display:flex; flex-direction:column; background:#fff; }
  h1 { font-size:18px; margin:0; padding:16px; border-bottom:1px solid #e4e4e7; }
  #chat { flex:1; overflow-y:auto; padding:16px; display:flex; flex-direction:column; gap:10px; }
  .msg { max-width:80%; padding:10px 14px; border-radius:14px; white-space:pre-wrap; line-height:1.4; }
  .user { align-self:flex-end; background:#2563eb; color:#fff; }
  .bot { align-self:flex-start; background:#f4f4f5; color:#18181b; }
  #bar { display:flex; gap:8px; padding:12px; border-top:1px solid #e4e4e7; }
  #q { flex:1; padding:12px; border:1px solid #d4d4d8; border-radius:10px; font-size:15px; }
  button { padding:0 20px; border:0; border-radius:10px; background:#2563eb; color:#fff; font-size:15px; cursor:pointer; }
  button:disabled { opacity:.5; }
</style>
</head>
<body>
<div id="app">
  <h1>🤖 My Chatbot</h1>
  <div id="chat"></div>
  <div id="bar">
    <input id="q" placeholder="Ask me anything..." autofocus>
    <button id="send">Send</button>
  </div>
</div>
<script>
const chat = document.getElementById("chat");
const q = document.getElementById("q");
const send = document.getElementById("send");

function add(text, cls) {
  const d = document.createElement("div");
  d.className = "msg " + cls;
  d.textContent = text;
  chat.appendChild(d);
  chat.scrollTop = chat.scrollHeight;
  return d;
}

async function ask() {
  const text = q.value.trim();
  if (!text) return;
  q.value = "";
  add(text, "user");
  const thinking = add("Thinking...", "bot");
  send.disabled = true;
  try {
    const r = await fetch("/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: text})
    });
    const data = await r.json();
    thinking.textContent = data.reply || data.error;
  } catch (e) {
    thinking.textContent = "Network error.";
  }
  send.disabled = false;
  q.focus();
}

send.onclick = ask;
q.addEventListener("keydown", e => { if (e.key === "Enter") ask(); });
</script>
</body>
</html>
"""

history = []  # conversation so far (system prompt is added on each request)

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "").strip()
    if not user_msg:
        return jsonify(error="Empty message"), 400

    history.append({"role": "user", "content": user_msg})
    try:
        resp = client.chat.completions.create(
            model=MODEL,
            messages=[SYSTEM_PROMPT] + history[-20:],
        )
        reply = resp.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        return jsonify(reply=reply)
    except Exception as e:
        history.pop()  # remove the failed question so history stays clean
        return jsonify(error=f"Error: {e}"), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)