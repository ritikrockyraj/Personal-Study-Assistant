from typing import List
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
import src


class VectorStoreManager:
    def __init__(self):
        self.embeddings = None
        self.vector_store = None

    def _get_embeddings(self):
        if self.embeddings is None:
            self.embeddings = HuggingFaceEmbeddings(model_name=src.EMBEDDING_MODEL)
        return self.embeddings

    def build_index(self, chunks: List[Document]) -> None:
        if not chunks:
            raise ValueError("Cannot index an empty document.")
        self.vector_store = FAISS.from_documents(chunks, self._get_embeddings())

    def get_retriever(self, search_kwargs: dict = None):
        if self.vector_store is None:
            raise ValueError("Vector store not initialized.")
        return self.vector_store.as_retriever(search_kwargs=search_kwargs or {"k": src.TOP_K})

    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        if self.vector_store is None:
            raise ValueError("Vector store not initialized.")
        return self.vector_store.similarity_search(query, k=k)

    def save_index(self, path: str) -> None:
        if self.vector_store is None:
            raise ValueError("No index to save.")
        self.vector_store.save_local(path)

    def load_index(self, path: str) -> None:
        self.vector_store = FAISS.load_local(path, self._get_embeddings(), allow_dangerous_deserialization=True)
