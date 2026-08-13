from typing import List
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
import src


class VectorStoreManager:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )
        self.vector_store: FAISS = None

    def build_index(self, chunks: List[Document]) -> None:
        self.vector_store = FAISS.from_documents(chunks, self.embeddings)

    def get_retriever(self, search_kwargs: dict = None):
        if not self.vector_store:
            raise ValueError("Vector store not initialized. Call build_index() first.")
        kwargs = search_kwargs or {"k": 4}
        return self.vector_store.as_retriever(search_kwargs=kwargs)

    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        if not self.vector_store:
            raise ValueError("Vector store not initialized.")
        return self.vector_store.similarity_search(query, k=k)

    def save_index(self, path: str) -> None:
        if not self.vector_store:
            raise ValueError("No index to save.")
        self.vector_store.save_local(path)

    def load_index(self, path: str) -> None:
        self.vector_store = FAISS.load_local(
            path,
            self.embeddings,
            allow_dangerous_deserialization=True
        )
