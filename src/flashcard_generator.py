from typing import List, Dict
from langchain_core.prompts import ChatPromptTemplate
from src.quiz_generator import _json_from_response
from src.llm import get_llm


class FlashcardGenerator:
    def __init__(self, model_name=None, temperature=None):
        self.temperature = 0.4 if temperature is None else temperature
        self.llm = None

    def _model(self):
        if self.llm is None:
            self.llm = get_llm(self.temperature)
        return self.llm

    def create_flashcards(self, text: str, num_cards: int = 10) -> List[Dict[str, str]]:
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Create exactly {num_cards} useful study flashcards strictly from the source. Return only a JSON array with front, back, category fields."),
            ("human", "Source material:\n{text}"),
        ])
        response = (prompt | self._model()).invoke({"text": text[:30000], "num_cards": num_cards})
        cards = _json_from_response(response.content)
        return cards[:num_cards]

    def format_for_export(self, flashcards: List[Dict[str, str]]) -> str:
        return "\n\n".join(f"Card {i}:\nFront: {c['front']}\nBack: {c['back']}\nCategory: {c.get('category', 'General')}" for i, c in enumerate(flashcards, 1))
