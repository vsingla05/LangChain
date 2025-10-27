from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

prompt = PromptTemplate(
    template='generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

model = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic':'tigers'})
print(result)

chain.get_graph().print_ascii()  