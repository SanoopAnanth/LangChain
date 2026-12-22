from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='gpt-5.4-2026-03-05')

result = llm.invoke("Which is the Capital city of Karnataka?")

print(result)