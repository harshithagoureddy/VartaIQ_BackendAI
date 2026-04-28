from fastapi import FastAPI
from app.routes import router
from app.services.model_loader import load_model, get_model
from app.logger import setup_logger

logger = setup_logger()

app = FastAPI(title="AI Meeting Analyzer")


@app.on_event("startup")
async def startup_event():
    logger.info(" Starting application...")

    # Load model
    load_model()

    # Get model status
    tokenizer, model = get_model()

    if model is None or tokenizer is None:
        logger.warning(" Model failed to load, using fallback summarizer")
    else:
        logger.info(" Model loaded successfully")


# Include routes
app.include_router(router)