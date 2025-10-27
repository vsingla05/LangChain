from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

prompt1 = PromptTemplate(
    template='give detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='give 5 line summery on {text}',
    input_variables=['text']
)

parser = StrOutputParser()

model = ChatGoogleGenerativeAI(model='gemini-2.5-pro')

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic': 'Unemployment in India'})
print(result)

chain.get_graph().print_ascii()