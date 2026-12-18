from typing import List, Optional
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import src


class DocumentLoader:
    def __init__(self, chunk_size: int = None, chunk_overlap: int = None):
        self.chunk_size = chunk_size or src.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or src.CHUNK_OVERLAP
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
        self.documents: List[Document] = []
        self.chunks: List[Document] = []

    def load(self, file_path: str) -> List[Document]:
        if file_path.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
        elif file_path.endswith(".txt"):
            loader = TextLoader(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_path}")

        self.documents = loader.load()
        return self.documents

    def chunk_documents(self, documents: Optional[List[Document]] = None) -> List[Document]:
        docs = documents or self.documents
        if not docs:
            raise ValueError("No documents loaded. Call load() first.")
        self.chunks = self.text_splitter.split_documents(docs)
        if not self.chunks:
            raise ValueError(
                "No readable text found in this file. If it is a scanned PDF, "
                "upload an OCR-processed PDF or a TXT file."
            )
        return self.chunks

    def get_full_text(self) -> str:
        if not self.documents:
            raise ValueError("No documents loaded.")
        return "\n\n".join([doc.page_content for doc in self.documents])

    def load_and_chunk(self, file_path: str) -> List[Document]:
        self.load(file_path)
        return self.chunk_documents()
