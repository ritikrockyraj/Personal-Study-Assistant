import json
from typing import List, Dict, Any
from langchain_core.prompts import ChatPromptTemplate
from src.llm import get_llm


def _json_from_response(text: str):
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
    start, end = text.find("["), text.rfind("]")
    if start < 0 or end < start:
        raise ValueError("Model did not return a JSON array. Please try again.")
    return json.loads(text[start:end + 1])


class QuizGenerator:
    def __init__(self, model_name=None, temperature=None):
        self.temperature = 0.3 if temperature is None else temperature
        self.llm = None

    def _model(self):
        if self.llm is None:
            self.llm = get_llm(self.temperature)
        return self.llm

    def generate_quiz(self, text: str, num_questions: int = 5) -> List[Dict[str, Any]]:
        if not text.strip():
            raise ValueError("Document text is empty.")
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Create exactly {num_questions} source-grounded MCQs. Return only a JSON array. Each object must contain question, options (A-D), correct_answer (A/B/C/D), and explanation. Do not invent facts."),
            ("human", "Study material:\n{text}"),
        ])
        response = (prompt | self._model()).invoke({"text": text[:30000], "num_questions": num_questions})
        questions = _json_from_response(response.content)
        if not isinstance(questions, list) or not questions:
            raise ValueError("No quiz questions were generated.")
        return questions[:num_questions]

    def grade_quiz(self, questions: List[Dict[str, Any]], answers: List[str]) -> Dict[str, Any]:
        results = []
        for i, question in enumerate(questions):
            answer = answers[i] if i < len(answers) else ""
            correct_answer = str(question.get("correct_answer", "")).upper()
            is_correct = str(answer).upper() == correct_answer
            results.append({"question_number": i + 1, "user_answer": answer,
                "correct_answer": correct_answer, "is_correct": is_correct,
                "explanation": question.get("explanation", "")})
        correct = sum(r["is_correct"] for r in results)
        return {"score": correct / len(questions) * 100 if questions else 0.0,
                "correct": correct, "total": len(questions), "results": results}
