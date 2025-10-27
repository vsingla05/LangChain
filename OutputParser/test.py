from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from transformers import pipeline
import os

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

pipe = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    device=0  
)

llm = HuggingFacePipeline(pipeline=pipe)

model = ChatHuggingFace(llm=llm)


template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='Write a 5-line summary of the following text:\n{text}',
    input_variables=['text']
)

prompt1 = template1.invoke({'topic': 'Black Hole'})

result1 = model.invoke(prompt1)

prompt2 = template2.invoke({'text': result1.content})
result2 = model.invoke(prompt2)

print("\n--- Full Report ---\n")
print(result1.content)
print("\n--- 5-line Summary ---\n")
print(result2.content)
