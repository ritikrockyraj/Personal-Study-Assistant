"""Shared Groq chat-model factory; API keys are never hard-coded."""
import src


def get_llm(temperature=None):
    if not src.GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. Set it in your environment, .env file, "
            "or Streamlit secrets."
        )
    from langchain_groq import ChatGroq
    return ChatGroq(
        model=src.MODEL_NAME,
        temperature=src.TEMPERATURE if temperature is None else temperature,
        groq_api_key=src.GROQ_API_KEY,
    )
