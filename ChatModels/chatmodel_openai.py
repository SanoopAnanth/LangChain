from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-5.4-2026-03-05', temperature=0.6, max_completion_tokens=10)
result=model.invoke("Which is the capital city of Karnataka?")
print(result)