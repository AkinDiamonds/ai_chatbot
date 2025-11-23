import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def chat_with_gemini(system_prompt, user_message, model="gemini-2.5-flash"):
    # Create a new chat session
    chat = client.chats.create(model=model)

    # First, send the system prompt (which sets the behavior)
    if system_prompt:
        chat.send_message(system_prompt)

    # Then, send the user message and get response
    response = chat.send_message(user_message)
    return response

if __name__ == "__main__":
    system_instruction = "You are the best product design expert in silicon expert."
    user_input = "Hi Gemini, i want to integrate ai to the company's toothbrush, what can it do?"

    resp = chat_with_gemini(system_instruction, user_input)
    print("Gemini:", resp.text)
