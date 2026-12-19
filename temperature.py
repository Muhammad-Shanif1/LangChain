from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=30,
    # model_kwargs={
    #     "temperature": 0.7,
    # },
    temperature=0,
    max_retries=1,
    thinking_level="low",  # Reduces latency on Gemini 3.8 Flash
)
result=model.invoke("Write 5 lines poem about the beauty of nature.")

print(result.text)


"""
temperature controls the randomness of the output. A lower value makes the output more deterministic, while a higher value makes it more random.
Maximum temperature is 2.0, and the default value is 1.0.
Higher temperature values can lead to more creative and diverse responses, while lower values can produce more focused and consistent answers.
max_completion_tokens limits the number of tokens in the generated response.

if temperature is set to 0, the model will produce deterministic output, meaning it will generate the same response for the same input every time. This can be useful for tasks that require consistency and reliability in the generated text.
"""