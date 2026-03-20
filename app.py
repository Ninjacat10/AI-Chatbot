import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai

load_dotenv(".env.local")

app = Flask(__name__)

# Try to initialize the Gemini client on startup
try:
    client = genai.Client()
    # For a simple local app, we'll keep a unified chat session in memory
    chat = client.chats.create(model="gemini-2.5-flash")
except Exception as e:
    print(f"Startup warning - Gemini Initialization failed: {e}")
    client = None
    chat = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    if not chat:
        return jsonify({"error": "Gemini API client not initialized. Is your API key correct in .env.local?"}), 500
        
    data = request.json
    user_message = data.get("message", "")
    
    if not user_message.strip():
        return jsonify({"error": "Empty message."}), 400
        
    try:
        # Send message to Gemini and get the response
        response = chat.send_message(user_message)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("🚀 Starting Flask Web Server...")
    print("👉 Open http://127.0.0.1:5000 in your web browser!")
    app.run(debug=True, port=5000)
