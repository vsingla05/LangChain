from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()


model = ChatGoogleGenerativeAI(model="models/gemini-2.5-pro")
chat_history = [
    SystemMessage(content="You are a helpful assistant."),

]

while True:
    user_input = input("You: ")
    chat_history.appned(HumanMessage(content=user_input))
    if user_input.lower() in ['exit', 'quit']:
        break
    chat_history.append(AIMessage(content=result.content))
    result = model.invoke(user_input)
    print("AI:", result.content)

print(chat_history)