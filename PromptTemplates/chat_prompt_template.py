from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
('system', 'You are a helpful {domain} expert'),
('user', 'explain {topic} in simple terms'),
])

prompt = chat_template.invoke({'domain':'math', 'topic':'calculus'})

print(prompt)