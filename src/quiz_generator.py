import json
from typing import List, Dict, Any
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_classic.chains import LLMChain
import src


class QuizGenerator:
    def __init__(self, model_name: str = None, temperature: float = None):
        self.model_name = model_name or src.MODEL_NAME
        self.temperature = temperature if temperature is not None else 0.3
        self.llm = ChatGroq(
            model=self.model_name,
            temperature=self.temperature,
            groq_api_key=src.GROQ_API_KEY
        )

    def generate_quiz(self, text: str, num_questions: int = 5) -> List[Dict[str, Any]]:
        prompt_template = """
        Based on the following text, create {num_questions} multiple-choice questions.
        Each question should have 4 options (A, B, C, D) with one correct answer.

        Format the output as a JSON array of objects with this structure:
        [
            {{
                "question": "The question text",
                "options": {{
                    "A": "Option A",
                    "B": "Option B",
                    "C": "Option C",
                    "D": "Option D"
                }},
                "correct_answer": "A",
                "explanation": "Brief explanation of why this is correct"
            }}
        ]

        Text:
        {text}

        Output ONLY the JSON array, no additional text:
        """
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["text", "num_questions"]
        )
        chain = LLMChain(llm=self.llm, prompt=prompt)
        response = chain.invoke({"text": text, "num_questions": num_questions})
        output = response["text"].strip()

        if output.startswith("```json"):
            output = output[7:]
        if output.startswith("```"):
            output = output[3:]
        if output.endswith("```"):
            output = output[:-3]
        output = output.strip()

        questions = json.loads(output)
        return questions

    def grade_quiz(self, questions: List[Dict[str, Any]], answers: List[str]) -> Dict[str, Any]:
        correct = 0
        results = []

        for i, (question, answer) in enumerate(zip(questions, answers)):
            is_correct = answer.upper() == question["correct_answer"].upper()
            if is_correct:
                correct += 1
            results.append({
                "question_number": i + 1,
                "user_answer": answer,
                "correct_answer": question["correct_answer"],
                "is_correct": is_correct,
                "explanation": question["explanation"]
            })

        score = (correct / len(questions)) * 100 if questions else 0
        return {
            "score": score,
            "correct": correct,
            "total": len(questions),
            "results": results
        }
