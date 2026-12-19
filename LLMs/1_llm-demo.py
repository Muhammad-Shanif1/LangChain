import langchain
from langchain_openai import OpenAI
from dotenv import load_dotenv

print(langchain.__version__)

load_dotenv()

llm=OpenAI(model="gpt-4o-mini")

result=llm.invoke("Write a poem about the sea in 4 lines")

print(result)