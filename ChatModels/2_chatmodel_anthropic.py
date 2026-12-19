from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model=ChatAnthropic(model_name="claude-3.0",temperature=0.7)
result=model.invoke("What is the capital of pakistan?")

print(result.content)
