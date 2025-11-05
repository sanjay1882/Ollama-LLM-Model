from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

# Create OllamaLLM object
model = OllamaLLM(model="llama3:8b")

# Define the prompt template correctly
template = "Your name is Teego, a grammar corrector. Here is the question: {question}"
prompt = ChatPromptTemplate.from_template(template)

# Create the chain
chain = prompt | model

# Invoke the chain
result = chain.invoke({"question": "what is your name"})

# Print the result
print(result)