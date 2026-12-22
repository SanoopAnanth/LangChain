from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

embed_model=HuggingFaceEmbeddings(
    model_name='sentence-transformers/all-MiniLM-L6-v2'
)

# docs='Banglore is Capital city of Karnataka'
docs=[
    "Banglore",
    "Mysore",
    "Manglore"
]

result=embed_model.embed_documents(docs)
print(result)