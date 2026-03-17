#Streamlit + langchain + ollama (gemma2:2b)
import os
import streamlit as st

#import ollama LLM from langchain community package
from langchain_community.llms.ollama import Ollama

#Import prompt template to structure input
from langchain_core.prompts import ChatPromptTemplate

#Import output parser to convert model output into string
from langchain_core.output_parsers import StrOutputParser

#Step 1:Creates prompt templates
#This defines how the AI should behave and how it receives user input
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond clearly to the question asked."),
        ("human", "Question: {question}")
    ]
)

# Step 2:Streamlit App UI
# App Title
st.title("Radhika's AI Assistant : Langchain with gemma model (ollama)");
#Text input box for user question
input_text = st.text_input("What question do you have in you mind ?:")

# Step 3: Load ollama model
# Load local gemma model
llm = Ollama(model="gemma2:2b")

# Convert model output to string
output_parser = StrOutputParser()

# Creates langchain pipeline (Prompts -> Model -> Output parser)
chain = prompt | llm | output_parser

# Run model when user inputs questions
if(input_text):
    response = chain.invoke({"question": input_text})
    st.write(response)