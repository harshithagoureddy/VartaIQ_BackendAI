import logging
logger = logging.getLogger(__name__)
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = None
model = None
is_loaded = False 

def load_model():
    global tokenizer, model, is_loaded
    if is_loaded:
        return  

    try:
        logger.info(" Loading LED model (manual load)...")

        tokenizer = AutoTokenizer.from_pretrained("allenai/led-base-16384")
        model = AutoModelForSeq2SeqLM.from_pretrained("allenai/led-base-16384")

        is_loaded = True
        logger.info(" LED model loaded successfully")

    except Exception as e:
        logger.error(f"Model loading failed: {str(e)}")
        tokenizer = None
        model = None


def get_model():
    return tokenizer, model, is_loaded