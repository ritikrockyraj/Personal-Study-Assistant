import os
import sys
import tempfile
import unittest
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestDocumentLoader(unittest.TestCase):
    def setUp(self):
        from src.document_loader import DocumentLoader
        self.loader = DocumentLoader()

    def test_unsupported_file_type(self):
        with self.assertRaises(ValueError):
            self.loader.load("file.docx")

    def test_load_txt_file(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write("This is test content for the study assistant.")
            f.flush()
            temp_path = f.name
        try:
            docs = self.loader.load(temp_path)
            self.assertEqual(len(docs), 1)
            self.assertIn("test content", docs[0].page_content)
        finally:
            os.unlink(temp_path)

    def test_chunk_documents(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write("Word " * 500)
            f.flush()
            temp_path = f.name
        try:
            self.loader.load(temp_path)
            chunks = self.loader.chunk_documents()
            self.assertGreater(len(chunks), 0)
        finally:
            os.unlink(temp_path)

    def test_empty_document_error(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write(" \n\t ")
            f.flush()
            temp_path = f.name
        try:
            with self.assertRaisesRegex(ValueError, "No readable text found"):
                self.loader.load_and_chunk(temp_path)
        finally:
            os.unlink(temp_path)

    def test_get_full_text(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write("Hello World")
            f.flush()
            temp_path = f.name
        try:
            self.loader.load(temp_path)
            text = self.loader.get_full_text()
            self.assertEqual(text, "Hello World")
        finally:
            os.unlink(temp_path)

    def test_no_documents_error(self):
        with self.assertRaises(ValueError):
            self.loader.chunk_documents()


class TestQuizGenerator(unittest.TestCase):
    def test_grade_quiz_all_correct(self):
        from src.quiz_generator import QuizGenerator
        with patch.object(QuizGenerator, '__init__', lambda self, **kw: None):
            gen = QuizGenerator()
            questions = [
                {
                    "question": "Q1",
                    "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
                    "correct_answer": "A",
                    "explanation": "Because"
                },
                {
                    "question": "Q2",
                    "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
                    "correct_answer": "B",
                    "explanation": "Because"
                }
            ]
            result = gen.grade_quiz(questions, ["A", "B"])
            self.assertEqual(result["score"], 100.0)
            self.assertEqual(result["correct"], 2)

    def test_grade_quiz_partial(self):
        from src.quiz_generator import QuizGenerator
        with patch.object(QuizGenerator, '__init__', lambda self, **kw: None):
            gen = QuizGenerator()
            questions = [
                {
                    "question": "Q1",
                    "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
                    "correct_answer": "A",
                    "explanation": "Because"
                }
            ]
            result = gen.grade_quiz(questions, ["B"])
            self.assertEqual(result["score"], 0.0)
            self.assertEqual(result["correct"], 0)


class TestFlashcardGenerator(unittest.TestCase):
    def test_format_for_export(self):
        from src.flashcard_generator import FlashcardGenerator
        with patch.object(FlashcardGenerator, '__init__', lambda self, **kw: None):
            gen = FlashcardGenerator()
            cards = [
                {"front": "Term", "back": "Definition", "category": "Science"}
            ]
            output = gen.format_for_export(cards)
            self.assertIn("Term", output)
            self.assertIn("Definition", output)


class TestStudyAssistant(unittest.TestCase):
    def setUp(self):
        from src.assistant import StudyAssistant
        self.assistant = StudyAssistant()

    def test_no_document_error(self):
        with self.assertRaises(ValueError):
            self.assistant.summarize()

    def test_no_document_quiz_error(self):
        with self.assertRaises(ValueError):
            self.assistant.generate_quiz()

    def test_no_document_flashcards_error(self):
        with self.assertRaises(ValueError):
            self.assistant.create_flashcards()

    def test_no_document_ask_error(self):
        with self.assertRaises(ValueError):
            self.assistant.ask("What is this?")

    def test_document_info_empty(self):
        info = self.assistant.get_document_info()
        self.assertEqual(info["num_pages"], 0)
        self.assertEqual(info["num_chunks"], 0)


if __name__ == "__main__":
    unittest.main()
