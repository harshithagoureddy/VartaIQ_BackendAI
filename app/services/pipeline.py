import logging
logger = logging.getLogger(__name__)
from app.modules.preprocessing import preprocess_data
from app.modules.summarizer import Summarizer
from app.modules.action_items import extract_action_items
from app.modules.useless_talk import detect_useless_talk
from app.modules.speaker_analysis import analyze_speakers
from app.modules.scoring import calculate_score

summarizer = Summarizer()

def run_pipeline(data):
    try:
        logger.info("Starting pipeline...")

        data = preprocess_data(data)

        summary = summarizer.summarize(data)
        action_items = extract_action_items(data)
        useless = detect_useless_talk(data)
        speaker_stats = analyze_speakers(data)
        score = calculate_score(summary, action_items, useless, speaker_stats)

        logger.info("Pipeline completed successfully")

        return {
            "summary": summary,
            "action_items": action_items,
            "useless_talk": useless,
            "speaker_analysis": speaker_stats,
            "score": score
        }

    except Exception as e:
        logger.exception(f"Pipeline failed: {str(e)}")
        raise