# Personal Study Assistant

**Live Demo:** https://personal-study-assistant-6ko3kyog2n2utagbxf4oho.streamlit.app/

**GitHub:** https://github.com/ritikrockyraj/Personal-Study-Assistant

An end-to-end AI-powered study assistant that transforms PDF and TXT documents into interactive learning resources. It combines Retrieval-Augmented Generation (RAG), semantic search, document summarization, and AI-powered assessment in a single Streamlit application.

## Key Features

- **Document Processing:** Upload and process PDF/TXT files with page-level metadata and configurable text chunking.
- **Semantic Search:** Generate embeddings using Sentence Transformers (`all-MiniLM-L6-v2`) and store them in a FAISS vector index for efficient similarity-based retrieval.
- **RAG-Based Question Answering:** Ask questions about uploaded documents and receive context-aware answers with relevant source passages.
- **Document Summarization:** Generate summaries of long documents using a map-reduce summarization pipeline.
- **AI-Powered MCQ Generation:** Automatically generate multiple-choice questions from uploaded study materials.
- **Automated MCQ Grading:** Evaluate submitted answers using deterministic grading logic and provide scores.
- **Interactive Flashcards:** Generate flashcards from document content for active recall and revision.
- **Streamlit Interface:** User-friendly interface for document uploads, study operations, source inspection, and exporting generated outputs.

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Frontend | Streamlit |
| LLM Integration | Groq API |
| LLM Framework | LangChain |
| Embeddings | Sentence Transformers, MiniLM |
| Vector Database | FAISS |
| Document Processing | PDF/TXT parsing |
| Testing | Python unittest |
| Configuration | Environment Variables |

## System Architecture

1. **Document Ingestion:** Upload PDF/TXT documents and extract their text and page metadata.
2. **Text Processing:** Split extracted content into manageable chunks with configurable overlap.
3. **Embedding Generation:** Convert document chunks into vector embeddings using MiniLM.
4. **Vector Indexing:** Store embeddings in FAISS for efficient similarity search.
5. **Context Retrieval:** Retrieve the most relevant document chunks based on user queries.
6. **LLM Generation:** Send retrieved context to the Groq-hosted LLM to generate grounded answers.
7. **Study Operations:** Reuse the document content for summarization, MCQ generation, grading, and flashcard creation.

## Project Structure

```text
Personal-Study-Assistant/
│
├── app.py
├── src/
│   ├── llm.py
│   └── ...
├── tests/
├── outputs/
├── requirements.txt
├── .env.example
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Groq API key

### Installation

```bash
git clone https://github.com/ritikrockyraj/Personal-Study-Assistant.git

cd Personal-Study-Assistant

python -m venv .venv
```

Activate the virtual environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file using the example configuration:

```bash
cp .env.example .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=llama-3.1-8b-instant
TEMPERATURE=0.2
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
CHUNK_SIZE=1000
CHUNK_OVERLAP=150
TOP_K=5
```

### Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit, upload a PDF/TXT document, and click **Load Document** to start using the assistant.

The MiniLM embedding model is downloaded automatically during its first use.

## Configuration

| Variable | Description | Default |
|---|---|---|
| `GROQ_API_KEY` | Groq API authentication key | Required |
| `MODEL_NAME` | Chat completion model | `llama-3.1-8b-instant` |
| `TEMPERATURE` | LLM generation temperature | `0.2` |
| `EMBEDDING_MODEL` | Sentence Transformer model | `all-MiniLM-L6-v2` |
| `CHUNK_SIZE` | Number of characters per chunk | `1000` |
| `CHUNK_OVERLAP` | Overlapping characters between chunks | `150` |
| `TOP_K` | Number of retrieved chunks | `5` |

## Running Tests

Execute the test suite using:

```bash
python -m unittest discover -s tests -v
```

## Deployment

The application is deployed using **Streamlit Community Cloud**.

For deployment:
1. Connect the GitHub repository to Streamlit Community Cloud.
2. Configure `GROQ_API_KEY` under **App Settings → Secrets**.
3. Deploy the application using `app.py` as the entry point.

## Security & Limitations

- API credentials are managed through environment variables and should never be committed to GitHub.
- Uploaded documents are processed by the application.
- RAG-generated responses may contain inaccuracies; verify answers against the retrieved source passages.
- FAISS persistence uses pickle-backed files. Only load indexes from trusted sources.
- Free-tier LLM usage is subject to provider-specific rate limits and availability.

## Future Improvements

- Hybrid search combining semantic and keyword retrieval.
- Reranking for improved retrieval relevance.
- RAG evaluation using metrics such as Hit@K and faithfulness.
- Conversation memory and multi-document question answering.
- Improved document-processing and retrieval pipelines.

## Author

**Ritik Raj**  
B.Tech, Materials Engineering  
Motilal Nehru National Institute of Technology Allahabad

[GitHub](https://github.com/ritikrockyraj) | [LinkedIn](https://linkedin.com/in/ritik-raj-746121332)
