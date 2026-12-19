from langchain_core.prompts import ChatPromptTemplate
# ChatPromptTemplate is a specialized prompt template designed for chat-based interactions. 
# It allows you to define a sequence of messages, including system messages, human messages, and AI messages, to create a conversational flow. 
# This is particularly useful for building chatbots or AI assistants that need to maintain context and respond appropriately based on the conversation history.
chat_template=ChatPromptTemplate([
    ("system", "You are a helpful assistant that summarizes research papers."),
    ("human", "Summarize the research paper '{paper_input}' in a {style_input} style, with a {length_input} length of 1-2 paragraphs."),
])

prompt=chat_template.invoke({
    "paper_input": "Attention Is All You Need",
    "style_input": "beginner-friendly",
    "length_input": "short",
})

print(prompt)

# ChatPromptTemplate tells that the msg is from the system or human or AI. 