from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline
from langchain.prompts import PromptTemplate
from transformers.utils.logging import set_verbosity_error

def get_llm():
    set_verbosity_error()

    # Load Hugging Face Summarization Pipeline summarization
    model = pipeline("text2text-generation", model="facebook/bart-large-cnn", device=0)

    # Wrap it inside LangChain
    llm = HuggingFacePipeline(pipeline=model)
    return llm