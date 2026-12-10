import os
from app.components.pdf_loader import load_pdf_files,create_text_chunks
from app.components.vector_store import save_vector_store
from app.config.config import DB_FAISS_PATH

from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

def process_and_store_pdfs():
    try:
        logger.info("MAking the vectorstore....")
        
        documents = load_pdf_files()
        if not documents:
            logger.error("Vectorstore NOT created: no documents were loaded from the data folder")
            return False

        text_chunks = create_text_chunks(documents)
        if not text_chunks:
            logger.error("Vectorstore NOT created: 0 text chunks were generated")
            return False

        logger.info(f"Chunk count: {len(text_chunks)}")

        db = save_vector_store(text_chunks)
        if db is None:
            logger.error("Vectorstore NOT created: saving the vectorstore failed (see earlier errors)")
            return False

        logger.info("Vectorstore created sucesfully....")
        return True

    except Exception as e:
        error_message = CustomException("Faialedd to create vectorstore",e)
        logger.error(str(error_message))
        return False


if __name__=="__main__":
    import sys
    sys.exit(0 if process_and_store_pdfs() else 1)