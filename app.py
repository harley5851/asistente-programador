from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
MODEL = "mistralai/mistral-7b-instruct"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    user_input = data['queryResult']['queryText']

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "Eres un experto en programación. Responde con claridad, ejemplos y sin rodeos."},
            {"role": "user", "content": user_input}
        ]
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
    result = response.json()
    reply = result['choices'][0]['message']['content']
    return jsonify({'fulfillmentText': reply})

@app.route('/')
def home():
    return "Asistente programador activo."

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
