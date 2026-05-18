from pathlib import Path
from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[2]
VECTOR_DIR = BASE_DIR / "vector_store"


def load_vector_store():
    embeddings = OpenAIEmbeddings()

    return FAISS.load_local(
        str(VECTOR_DIR),
        embeddings,
        allow_dangerous_deserialization=True,
    )


def search_policy(query: str, k: int = 3) -> list[dict]:
    vector_store = load_vector_store()
    docs = vector_store.similarity_search(query, k=k)

    results = []

    for doc in docs:
        results.append({
            "content": doc.page_content,
            "source": doc.metadata.get("source", "unknown"),
        })

    return results


if __name__ == "__main__":
    results = search_policy("When should a home loan application require human credit review?")

    for i, result in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", result["source"])
        print(result["content"][:500])