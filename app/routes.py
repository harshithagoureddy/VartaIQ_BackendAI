from fastapi import APIRouter, UploadFile, File, HTTPException
from app.schemas import TranscriptRequest, AnalysisResponse
from app.services.pipeline import run_pipeline
import logging
logger = logging.getLogger(__name__)

router = APIRouter()

# JSON input endpoint
@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_meeting(request: TranscriptRequest):
    try:
        data = [item.dict() for item in request.transcript]
        result = run_pipeline(data)
        return result

    except Exception as e:
        logger.error(f"Error in /analyze: {str(e)}")
        raise HTTPException(status_code=500, detail="Processing failed")


# File upload endpoint (TXT transcript)
@router.post("/upload")
async def upload_transcript(file: UploadFile = File(...)):
    try:
        content = await file.read()
        text = content.decode("utf-8")

        data = []
        for line in text.split("\n"):
            if ":" in line:
                speaker, msg = line.split(":", 1)
                data.append({
                    "speaker": speaker.replace("[", "").replace("]", "").strip(),
                    "text": msg.strip()
                })

        result = run_pipeline(data)
        return result

    except Exception as e:
        logger.error(f"Error in /upload: {str(e)}")
        raise HTTPException(status_code=500, detail="File processing failed")