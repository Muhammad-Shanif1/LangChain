from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite", # Switch to "gemini-2.5-flash" if 503 persists
    timeout=30,
    max_retries=3, # Increased retries for temporary 503 spikes
    thinking_level="low",
)

class Report(BaseModel):
    name: str = Field(description="Name of a report")
    summary: str = Field(description="A 5-line summary of the report")

parser = PydanticOutputParser(pydantic_object=Report)

# 1st prompt -> detailed report
template1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)

# 2nd prompt -> structured summary (includes format_instructions)
template2 = PromptTemplate(
    template="Summarize the following text into 5 lines.\n{format_instructions}\n\nText:\n{text}",
    input_variables=["text"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

# Notice StrOutputParser() extracts the text before passing to template2
chain = template1 | model | StrOutputParser() | template2 | model | parser

result = chain.invoke({"topic": "Big Bang Theory"})
print(result)

chain.get_graph().print_ascii()