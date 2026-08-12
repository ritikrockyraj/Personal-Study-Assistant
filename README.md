# Personal Study Assistant

An AI-powered Personal Study Assistant built with LangChain that helps students learn efficiently through automated summarization, quiz generation, flashcard creation, and intelligent Q&A from study materials.

## Features

- **Document Ingestion** - Load PDFs, text files, and notes into the study system
- **Smart Summarization** - Generate concise summaries of lengthy study materials
- **Quiz Generation** - Automatically create multiple-choice quizzes from content
- **Flashcard Creation** - Generate flashcards for active recall practice
- **Intelligent Q&A** - Ask questions about your study materials with RAG-based retrieval
- **Study Session Tracking** - Track progress and review performance

## Tech Stack

- **LangChain** - Core LLM framework and chain orchestration
- **OpenAI** - Language model for text generation
- **FAISS** - Vector store for semantic search and retrieval
- **Streamlit** - Interactive web interface
- **PyPDF2** - PDF document processing

## Project Structure

```
Personal-Study-Assistant/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variable template
├── README.md                   # Project documentation
├── src/
│   ├── __init__.py
│   ├── assistant.py            # Core study assistant orchestrator
│   ├── document_loader.py      # Document ingestion and processing
│   ├── summarizer.py           # Content summarization engine
│   ├── quiz_generator.py       # Quiz generation module
│   ├── flashcard_generator.py  # Flashcard creation module
│   ├── qa_engine.py            # Question-answering with RAG
│   └── vector_store.py         # Vector storage and retrieval
├── data/                       # Uploaded study materials
├── outputs/                    # Generated summaries, quizzes, flashcards
└── tests/
    └── test_assistant.py       # Unit tests
```

## Getting Started

### Prerequisites

- Python 3.9 or higher
- OpenAI API key

### Installation

1. Clone the repository:

```bash
git clone https://github.com/ritikrockyraj/Personal-Study-Assistant.git
cd Personal-Study-Assistant
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up environment variables:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

5. Run the application:

```bash
streamlit run app.py
```

## Usage

1. Launch the app and navigate to the sidebar
2. Upload your study materials (PDF or TXT files)
3. Choose an action:
   - **Summarize** - Get a concise summary of your material
   - **Generate Quiz** - Create a quiz to test your knowledge
   - **Create Flashcards** - Generate flashcards for review
   - **Ask Questions** - Query your materials with natural language
4. Review generated content in the outputs folder

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Required |
| `MODEL_NAME` | OpenAI model to use | `gpt-3.5-turbo` |
| `TEMPERATURE` | Sampling temperature | `0.7` |
| `CHUNK_SIZE` | Text chunk size for processing | `1000` |
| `CHUNK_OVERLAP` | Overlap between chunks | `200` |

## API Reference

### StudyAssistant

The main orchestrator class that coordinates all study modules.

```python
from src.assistant import StudyAssistant

assistant = StudyAssistant()
assistant.load_document("path/to/document.pdf")
summary = assistant.summarize()
quiz = assistant.generate_quiz(num_questions=5)
flashcards = assistant.create_flashcards(num_cards=10)
answer = assistant.ask("What is the main topic?")
```

### DocumentLoader

Handles ingestion and preprocessing of study materials.

```python
from src.document_loader import DocumentLoader

loader = DocumentLoader()
documents = loader.load("path/to/file.pdf")
chunks = loader.chunk_documents(documents)
```

### Summarizer

Generates summaries using LangChain's summarization chains.

```python
from src.summarizer import Summarizer

summarizer = Summarizer()
summary = summarizer.summarize(text)
```

## License

MIT License
