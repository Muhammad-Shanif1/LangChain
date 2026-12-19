from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini",temperature=0.7,max_completion_tokens=10)
result=model.invoke("What is the capital of pakistan?")

print(result)
print(result.content)

"""
temperature controls the randomness of the output. A lower value makes the output more deterministic, while a higher value makes it more random.
Maximum temperature is 2.0, and the default value is 1.0.
Higher temperature values can lead to more creative and diverse responses, while lower values can produce more focused and consistent answers.
max_completion_tokens limits the number of tokens in the generated response.
"""