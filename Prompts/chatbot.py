from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=30,
    temperature=0,
    max_retries=1,
    thinking_level="low",  # Reduces latency on Gemini 3.8 Flash
)
chat_history = []
while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        break
    chat_history.append(user_input)
    response = model.invoke(chat_history)
    chat_history.append(response.text)
    print("AI: ", response.text)

print(chat_history)    