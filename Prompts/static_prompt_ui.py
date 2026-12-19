from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=30,
    temperature=0,
    max_retries=1,
    thinking_level="low",  # Reduces latency on Gemini 3.8 Flash
)

st.header("Summarize Tool")

user_inpot=st.text_input("Enter your prompt here")

if st.button("Submit"):
    with st.spinner("Generating summary..."):
        response = model.invoke(user_inpot)
        st.success("Summary generated successfully!")
        st.write(response.text)
