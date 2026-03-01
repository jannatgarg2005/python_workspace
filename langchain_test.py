from langchain.llms.fake import FakeListLLM
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

# Create a fake LLM that always returns "Hello!"
llm = FakeListLLM(responses=["Hello!"])

# Define a simple prompt
prompt = PromptTemplate.from_template("Say something to {name}")

# Create the chain
chain = LLMChain(llm=llm, prompt=prompt)

# Run it
result = chain.run("Jannat")
print("LangChain output:", result)