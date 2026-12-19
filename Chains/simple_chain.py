from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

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

class Person(BaseModel):

    name: str = Field(description='Name of the person')
    age: int = Field(gt=18, description='Age of the person')
    city: str = Field(description='Name of the city the person belongs to')

parser = PydanticOutputParser(pydantic_object=Person)

prompt = PromptTemplate(
    template='Generate the name, age and city of a fictional {place} person \n {format_instruction}',
    input_variables=['place'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

# promptt=prompt.invoke({'place':'sri lankan'})
# print(promptt)

chain = prompt | model | parser

result = chain.invoke({'place':'sri lankan'})

print(result)

chain.get_graph().print_ascii()