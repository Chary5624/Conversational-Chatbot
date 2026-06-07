import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load your API key from .env file
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Initialize the model
#model = genai.GenerativeModel("gemini-2.5-flash")
model = genai.GenerativeModel("gemini-3-pro-preview")

# Create a chat session (to maintain conversation context)
chat = model.start_chat(history=[])

print("🤖 Gemini Chatbot (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Chatbot: Goodbye 👋")
        break

    response = chat.send_message(user_input)
    print("Chatbot:", response.text)
