from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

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


parser = JsonOutputParser()

template = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}',    # format_instruction is used to tell the model how to format the output. It is provided by the parser.
    input_variables=["topic"],
    partial_variables={'format_instruction': parser.get_format_instructions()}    # get_format_instructions() is used to get the format instructions from the parser.
# partial_variables are used to provide variables that are not provided by the user.
)


# prompt = template.invoke(({'topic':'black hole'}))
# result = model.invoke(prompt)
# final_result = parser.parse(result.content)

chain = template | model | parser

result = chain.invoke({'topic':'black hole'})

print(result)


# Json output parser donesn't enforce the format/schema of the output. We used structured output parser for that. 