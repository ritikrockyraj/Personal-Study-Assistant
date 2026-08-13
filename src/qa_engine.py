from typing import List, Optional
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.documents import Document
from src.vector_store import VectorStoreManager
import src


class QAEngine:
    def __init__(self, model_name: str = None, temperature: float = None):
        self.model_name = model_name or src.MODEL_NAME
        self.temperature = temperature if temperature is not None else 0.0
        self.llm = ChatGroq(
            model=self.model_name,
            temperature=self.temperature,
            groq_api_key=src.GROQ_API_KEY
        )
        self.vector_store_manager = VectorStoreManager()
        self.qa_chain: Optional[RetrievalQA] = None

    def build_index(self, chunks: List[Document]) -> None:
        self.vector_store_manager.build_index(chunks)

        prompt_template = """
        Use the following context to answer the question at the end.
        If you don't know the answer based on the context, say so.
        Do not make up information that is not in the context.

        Context:
        {context}

        Question: {question}

        Provide a clear, accurate, and detailed answer based on the context above.
        """
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )

        retriever = self.vector_store_manager.get_retriever()
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            chain_type_kwargs={"prompt": prompt},
            return_source_documents=True
        )

    def ask(self, question: str) -> dict:
        if not self.qa_chain:
            raise ValueError("No index built. Call build_index() first with document chunks.")
        result = self.qa_chain.invoke({"query": question})
        return {
            "answer": result["result"],
            "source_documents": [
                doc.page_content for doc in result.get("source_documents", [])
            ]
        }
