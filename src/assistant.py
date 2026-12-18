from typing import List, Dict, Any, Optional
from src.document_loader import DocumentLoader
from src.summarizer import Summarizer
from src.quiz_generator import QuizGenerator
from src.flashcard_generator import FlashcardGenerator
from src.qa_engine import QAEngine
from src.vector_store import VectorStoreManager
from langchain_core.documents import Document


class StudyAssistant:
    def __init__(self):
        self.document_loader = DocumentLoader()
        self.summarizer = Summarizer()
        self.quiz_generator = QuizGenerator()
        self.flashcard_generator = FlashcardGenerator()
        self.qa_engine = QAEngine()
        self.vector_store_manager = VectorStoreManager()
        self.loaded_file_path: Optional[str] = None
        self.documents: List[Document] = []
        self.chunks: List[Document] = []

    def load_document(self, file_path: str) -> str:
        document_loader = DocumentLoader()
        documents = document_loader.load(file_path)
        chunks = document_loader.chunk_documents(documents)
        self.qa_engine.build_index(chunks)
        self.document_loader = document_loader
        self.loaded_file_path = file_path
        self.documents = documents
        self.chunks = chunks
        return f"Loaded {len(self.documents)} pages, split into {len(self.chunks)} chunks."

    def get_full_text(self) -> str:
        return self.document_loader.get_full_text()

    def summarize(self) -> str:
        if not self.chunks:
            raise ValueError("No document loaded. Call load_document() first.")
        if len(self.chunks) > 5:
            return self.summarizer.summarize_chunks(self.chunks)
        return self.summarizer.summarize(self.get_full_text())

    def generate_quiz(self, num_questions: int = 5) -> List[Dict[str, Any]]:
        if not self.chunks:
            raise ValueError("No document loaded. Call load_document() first.")
        text = self.get_full_text()
        return self.quiz_generator.generate_quiz(text, num_questions)

    def grade_quiz(self, questions: List[Dict[str, Any]], answers: List[str]) -> Dict[str, Any]:
        return self.quiz_generator.grade_quiz(questions, answers)

    def create_flashcards(self, num_cards: int = 10) -> List[Dict[str, str]]:
        if not self.chunks:
            raise ValueError("No document loaded. Call load_document() first.")
        text = self.get_full_text()
        return self.flashcard_generator.create_flashcards(text, num_cards)

    def ask(self, question: str) -> Dict[str, Any]:
        if not self.chunks:
            raise ValueError("No document loaded. Call load_document() first.")
        return self.qa_engine.ask(question)

    def get_document_info(self) -> Dict[str, Any]:
        return {
            "file_path": self.loaded_file_path,
            "num_pages": len(self.documents),
            "num_chunks": len(self.chunks),
            "total_characters": len(self.get_full_text()) if self.documents else 0
        }
