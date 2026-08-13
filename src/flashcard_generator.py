import json
from typing import List, Dict, Any
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_classic.chains import LLMChain
import src


class FlashcardGenerator:
    def __init__(self, model_name: str = None, temperature: float = None):
        self.model_name = model_name or src.MODEL_NAME
        self.temperature = temperature if temperature is not None else 0.5
        self.llm = ChatGroq(
            model=self.model_name,
            temperature=self.temperature,
            groq_api_key=src.GROQ_API_KEY
        )

    def create_flashcards(self, text: str, num_cards: int = 10) -> List[Dict[str, str]]:
        prompt_template = """
        Based on the following text, create {num_cards} study flashcards.
        Each flashcard should have a front (question/term) and back (answer/definition).

        Format the output as a JSON array of objects:
        [
            {{
                "front": "Question or term",
                "back": "Answer or definition",
                "category": "Topic category"
            }}
        ]

        Text:
        {text}

        Output ONLY the JSON array, no additional text:
        """
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["text", "num_cards"]
        )
        chain = LLMChain(llm=self.llm, prompt=prompt)
        response = chain.invoke({"text": text, "num_cards": num_cards})
        output = response["text"].strip()

        if output.startswith("```json"):
            output = output[7:]
        if output.startswith("```"):
            output = output[3:]
        if output.endswith("```"):
            output = output[:-3]
        output = output.strip()

        flashcards = json.loads(output)
        return flashcards

    def format_for_export(self, flashcards: List[Dict[str, str]]) -> str:
        lines = []
        for i, card in enumerate(flashcards, 1):
            lines.append(f"Card {i}:")
            lines.append(f"  Front: {card['front']}")
            lines.append(f"  Back: {card['back']}")
            lines.append(f"  Category: {card.get('category', 'General')}")
            lines.append("")
        return "\n".join(lines)
