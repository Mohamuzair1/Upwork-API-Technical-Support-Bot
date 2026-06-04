import os
import requests

from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load environment variables
load_dotenv()

API_KEY = os.getenv("DEEPINFRA_API_KEY")

# Lazy-load the embedding model and FAISS vector store so Streamlit can start
# without importing heavy models at startup.
_embedding_model = None
_db = None

def get_embedding_model():
    global _embedding_model
    if _embedding_model is None:
        _embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
    return _embedding_model


def get_db():
    global _db
    if _db is None:
        _db = FAISS.load_local(
            "vectorstore",
            get_embedding_model(),
            allow_dangerous_deserialization=True
        )
    return _db


def retrieve_documents(query):
    docs = get_db().similarity_search(query, k=3)
    return docs


def ask_llm(context, question):

    prompt = f"""
You are a Senior Upwork API Consultant.

Answer ONLY using the provided documentation.

If the answer is not present in the documentation, respond exactly with:

I'm sorry, but the provided documentation does not contain that information.

Documentation:
{context}

Question:
{question}
"""

    url = "https://api.deepinfra.com/v1/openai/chat/completions"
    model_name = "meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo"
    
    print(f"API URL: {url}")
    print(f"Model: {model_name}")
    print(f"API Key present: {bool(API_KEY)}")

    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": model_name,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a Senior Upwork API Consultant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2
        }
    )

    print(f"Response status: {response.status_code}")
    print(f"Response text: {response.text}")

    result = response.json()

    return result["choices"][0]["message"]["content"]


def rag_query(question):

    docs = retrieve_documents(question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    answer = ask_llm(
        context,
        question
    )

    return answer, docs