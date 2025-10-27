from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

llm = ChatGoogleGenerativeAI(model='gemini-2.5-pro')

prompt = PromptTemplate(
    template='suggest a catchy blog title about {topic}',
    input_variables=['topic']
)

chain = LLMChain(llm=llm, prompt=prompt)

topic = input('Enter a topic')
output = chain.run(topic)

print(output)