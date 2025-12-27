from google import genai
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
client=genai.Client(api_key="YOUR_API_KEY")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat',methods=['POST'])
def chat():
    prompt=request.json["message"]
    response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return jsonify({"reply":response.text})

app.run(port="9000")