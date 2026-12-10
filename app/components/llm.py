from langchain_groq import ChatGroq
from app.config.config import GROQ_API_KEY, GROQ_MODEL

from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

def load_llm(api_key: str = GROQ_API_KEY, model_name: str = GROQ_MODEL):
    try:
        if not api_key:
            raise CustomException("GROQ_API_KEY is not set (add it to .env)")

        logger.info("Loading LLM from Groq...")

        llm = ChatGroq(
            model=model_name,
            temperature=0.3,
            max_tokens=1024,  # reasoning models spend part of the budget thinking
            reasoning_effort="low",
            api_key=api_key,
        )

        logger.info("LLM loaded successfully from Groq.")
        return llm

    except Exception as e:
        error_message = CustomException("Failed to load an LLM from Groq", e)
        logger.error(str(error_message))
        return None
