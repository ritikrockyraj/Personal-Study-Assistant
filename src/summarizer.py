from typing import List
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from src.llm import get_llm


class Summarizer:
    def __init__(self, model_name=None, temperature=None):
        self.temperature = 0.2 if temperature is None else temperature
        self.llm = None

    def _model(self):
        if self.llm is None:
            self.llm = get_llm(self.temperature)
        return self.llm

    def summarize(self, text: str) -> str:
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Summarize the supplied study text accurately. Organize the main idea, key concepts, and important details. Do not add unsupported claims."),
            ("human", "{text}"),
        ])
        return (prompt | self._model()).invoke({"text": text[:30000]}).content

    def summarize_chunks(self, chunks: List[Document]) -> str:
        # Map-reduce: summarize each chunk, then synthesize the section summaries.
        map_prompt = ChatPromptTemplate.from_messages([
            ("system", "Summarize this section faithfully in concise study notes; retain key terms and facts."),
            ("human", "{text}"),
        ])
        llm = self._model()
        mapped = [(map_prompt | llm).invoke({"text": d.page_content}).content for d in chunks]
        combine_prompt = ChatPromptTemplate.from_messages([
            ("system", "Combine these section notes into a coherent, non-repetitive document summary. Preserve key ideas and distinctions; do not introduce facts."),
            ("human", "{text}"),
        ])
        return (combine_prompt | self.llm).invoke({"text": "\n\n".join(mapped)}).content
