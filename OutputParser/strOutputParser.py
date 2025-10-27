from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from transformers import pipeline
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

model = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='Write a 5-line summary of the following text:\n{text}',
    input_variables=['text']
)

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser

result = chain.invoke({'topic': 'Black Hole'})
    
print(result)
