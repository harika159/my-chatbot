🤖 My Chatbot

Hello! 👋

This is my chatbot. A chatbot is like a talking friend inside the computer. You type a question, and it types the answer back to you.

You can ask it things like:

"What is the sun?"
"Tell me a story."
"What is 2 + 2?"
🧠 How does it work? (Very easy)
You write a question in the box. ✏️
You press Send. 📤
The computer sends your question to a smart brain on the internet. 🌐
The brain thinks and sends the answer back. 💭
You read the answer on the screen. 📖
📁 What is inside this folder?
File	What it does
app.py	The main file. It makes the chatbot work.
requirements.txt	A shopping list of the tools the chatbot needs.
.env	A secret box that keeps the secret key safe. 🔑
.env.example	A sample of how the secret box should look.
.gitignore	Tells GitHub: "Do not take my secret key!"
README.md	This file. It explains everything.
🚀 How to start the chatbot
Step 1: Get a secret key 🔑

Go to console.groq.com/keys and make a new key. It is like a magic password for the chatbot's brain. Never show your key to anyone!

Step 2: Put the key in the secret box
Make a copy of .env.example and name it .env
Open .env and write your key like this:
GROQ_API_KEY=your_key_here
Step 3: Get the tools 🧰

Open the terminal in this folder and type:

pip install -r requirements.txt
Step 4: Turn on the chatbot ▶️
python app.py
Step 5: Open it and chat! 💬

Open your internet browser and go to:

http://localhost:5000

Now type a question and press Send. 🎉

🛠️ What is the chatbot made of?
Python 🐍 is the language the computer understands.
Flask 🌶️ makes a small website on your own computer.
Groq ⚡ is the smart brain that gives the answers.
🆘 Something is wrong? Try this
Problem	What to do
It says "No module named groq"	Type: python -m pip install groq flask python-dotenv
It says "model not found"	Change the MODEL name in app.py to a new one
It says "API key" error	Check that your .env file has the right key
The page does not open	Make sure python app.py is still running
⚠️ Very important rule

Never share your secret key with friends, on the internet, or on GitHub. If you show it by mistake, delete it and make a new one. 🔒

Made by Harika
