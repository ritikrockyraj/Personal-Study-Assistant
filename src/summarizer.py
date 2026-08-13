from typing import List
from langchain_classic.chains.summarize import load_summarize_chain
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.documents import Document
import src


class Summarizer:
    def __init__(self, model_name: str = None, temperature: float = None):
        self.model_name = model_name or src.MODEL_NAME
        self.temperature = temperature or src.TEMPERATURE
        self.llm = ChatGroq(
            model=self.model_name,
            temperature=self.temperature,
            groq_api_key=src.GROQ_API_KEY
        )

    def summarize(self, text: str) -> str:
        prompt_template = """
        Write a concise summary of the following text. Capture the key points,
        main ideas, and important details in a clear and organized manner.

        Text:
        {text}

        CONCISE SUMMARY:
        """
        prompt = PromptTemplate(template=prompt_template, input_variables=["text"])
        chain = load_summarize_chain(
            self.llm,
            chain_type="stuff",
            prompt=prompt
        )
        docs = [Document(page_content=text)]
        result = chain.invoke(docs)
        return result["output_text"]

    def summarize_chunks(self, chunks: List[Document]) -> str:
        map_prompt_template = """
        Write a concise summary of the following:
        "{text}"
        CONCISE SUMMARY:
        """
        map_prompt = PromptTemplate(
            template=map_prompt_template,
            input_variables=["text"]
        )

        combine_prompt_template = """
        The following is a set of summaries from different sections of a document:
        {text}

        Based on these summaries, create a comprehensive final summary that:
        1. Identifies the main topic and purpose
        2. Lists all key points and concepts
        3. Highlights important details and examples
        4. Flows logically from one point to the next

        COMPREHENSIVE SUMMARY:
        """
        combine_prompt = PromptTemplate(
            template=combine_prompt_template,
            input_variables=["text"]
        )

        chain = load_summarize_chain(
            self.llm,
            chain_type="map_reduce",
            map_prompt=map_prompt,
            combine_prompt=combine_prompt
        )
        result = chain.invoke(chunks)
        return result["output_text"]
