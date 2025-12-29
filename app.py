from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
import streamlit as st
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"), model="gpt-4o", temperature=0.5)

prompt = PromptTemplate(
    input_variables= ["bullet_points"],
    template= """
    You are an expert email writer . Using the following bullet points, draft a professional, friendly email:
    {bullet_points}

    Make sure the email has a greeting, clearc structure and closing
    """
)

parser = StrOutputParser()

chain = prompt | llm | parser

st.title("Smart Email Writer")
st.write("Enter key bullet points for your email below : ")
bullet_points = st.text_area("Bullet_points", height=200)

if st.button("Generate Email"):
    if bullet_points.strip() == "":
        st.warning("Please enter some bullet points...")
    else:
        email = chain.invoke({"bullet_points": bullet_points, }) 
        st.subheader("Drafted Email")
        st.write(email)

