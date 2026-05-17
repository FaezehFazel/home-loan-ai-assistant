from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[2]
DOCS_DIR = BASE_DIR / "documents"
VECTOR_DIR = BASE_DIR / "vector_store"


def load_markdown_documents():
    documents = []

    for file_path in DOCS_DIR.rglob("*.md"):
        loader = TextLoader(str(file_path), encoding="utf-8")
        loaded_docs = loader.load()

        for doc in loaded_docs:
            doc.metadata["source"] = str(file_path.relative_to(BASE_DIR))

        documents.extend(loaded_docs)

    return documents


def build_vector_store():
    documents = load_markdown_documents()

    if not documents:
        raise ValueError(f"No markdown documents found in: {DOCS_DIR}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100,
    )

    chunks = splitter.split_documents(documents)

    embeddings = OpenAIEmbeddings()

    vector_store = FAISS.from_documents(chunks, embeddings)
    vector_store.save_local(str(VECTOR_DIR))

    print("Vector store created successfully.")
    print(f"Documents loaded: {len(documents)}")
    print(f"Chunks created: {len(chunks)}")
    print(f"Saved to: {VECTOR_DIR}")


if __name__ == "__main__":
    build_vector_store()