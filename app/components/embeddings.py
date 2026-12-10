from langchain_huggingface import HuggingFaceEmbeddings

from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

def get_embedding_model():
    try:
        logger.info("Intializing our Huggingface embedding model")

        model_name = "sentence-transformers/all-MiniLM-L6-v2"

        try:
            model = HuggingFaceEmbeddings(model_name=model_name)
        except Exception as net_err:
            # Hub unreachable (offline / DNS failure): use the locally cached copy
            logger.warning(f"Hub unreachable ({net_err}); retrying from local cache only")
            model = HuggingFaceEmbeddings(
                model_name=model_name,
                model_kwargs={"local_files_only": True},
            )

        logger.info("Huggingface embedding model loaded sucesfully....")

        return model
    
    except Exception as e:
        error_message=CustomException("Error occured while loading embedding model" , e)
        logger.error(str(error_message))
        raise error_message