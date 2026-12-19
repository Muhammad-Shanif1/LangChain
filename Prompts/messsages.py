from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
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

messages=[
    SystemMessage(content="You are a helpful assistant that summarizes research papers."),
    HumanMessage(content="Summarize the research paper 'Attention Is All You Need' in a beginner-friendly style, with a short length of 1-2 paragraphs."),

]

response = model.invoke(messages)
messages.append(AIMessage(content=response.text))
print(messages)