from typing import List
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from src.vector_store import VectorStoreManager
from src.llm import get_llm
import src


class QAEngine:
    def __init__(self, model_name=None, temperature=None):
        self.temperature = 0.0 if temperature is None else temperature
        self.llm = None
        self.vector_store_manager = VectorStoreManager()

    def _model(self):
        if self.llm is None:
            self.llm = get_llm(self.temperature)
        return self.llm

    def build_index(self, chunks: List[Document]) -> None:
        self.vector_store_manager.build_index(chunks)

    def ask(self, question: str) -> dict:
        if not self.vector_store_manager.vector_store:
            raise ValueError("No index built. Load a document first.")
        docs = self.vector_store_manager.similarity_search(question, k=src.TOP_K)
        context = "\n\n".join(f"[Source {i+1} | page {d.metadata.get('page', '?')}] {d.page_content}" for i, d in enumerate(docs))
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Answer using only the supplied study context. If it does not contain the answer, say you cannot find it in the uploaded material. Cite source labels such as [Source 1]. Do not make up facts."),
            ("human", "Context:\n{context}\n\nQuestion: {question}"),
        ])
        response = (prompt | self._model()).invoke({"context": context, "question": question})
        return {"answer": response.content, "source_documents": docs}
