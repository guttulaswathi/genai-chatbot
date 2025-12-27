🤖 GenAI Chatbot using Gemini API & Flask

A Generative AI chatbot built using Google Gemini 2.5 Flash, Flask, and a modern Tailwind CSS UI.
This project demonstrates how to integrate a Large Language Model (LLM) into a full-stack web application.

🚀 Features

🔮 Powered by Google Gemini 2.5 Flash
🧠 Real-time AI chat responses
🎨 Clean & responsive Tailwind CSS UI
⚙️ Flask-based backend API
🔐 Secure API key handling using environment variables
🌐 JSON-based client–server communication

🛠 Tech Stack

Python
Flask
Google Gemini API
HTML / JavaScript
Tailwind CSS

📂 Project Structure

genai-chatbot/
│── main.py
│── requirements.txt
│── templates/
│ └── index.html
│── .gitignore
│── README.md

⚙️ Installation & Setup

1️⃣ Clone the Repository
git clone https://github.com/your-username/genai-chatbot.git
cd genai-chatbot

2️⃣ Create Virtual Environment (Optional)
python -m venv venv
source venv/bin/activate
(Windows: venv\Scripts\activate)

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Set Environment Variable
Create a .env file and add:
GEMINI_API_KEY=your_api_key_here

5️⃣ Run the Application
python main.py
Open in browser:
http://127.0.0.1:9000

🧠 How It Works

User enters a message in the chat UI
Frontend sends the message to Flask backend (/chat)
Flask sends the prompt to the Gemini API
AI response is returned and displayed in the UI

🧪 Use Cases

AI-powered chat assistants
GenAI learning projects
LLM API integration demos
Resume & portfolio projects

📌 Category

Generative AI | LLM | AI Chatbot | Gemini API | Flask

📈 Future Enhancements

Conversation memory
Streaming responses
Authentication

Cloud deployment (Render / Railway)

👤 Author
Guttula Swathi
B.Tech Student | GenAI Enthusias