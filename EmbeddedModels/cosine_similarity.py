from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv

load_dotenv()

embed_model=HuggingFaceEmbeddings(
    model_name='sentence-transformers/all-MiniLM-L6-v2'
)

query="Who is the younger member of the family?"

docs=[
    "Sanoop is younger member of the family and is the second son",
    "Anoop is first son of his family",
    "Ananth is elder member of the family"
]

document_embedding=embed_model.embed_documents(docs)
query_embedding=embed_model.embed_query(query)
result=cosine_similarity([query_embedding],document_embedding)
print(str(result))