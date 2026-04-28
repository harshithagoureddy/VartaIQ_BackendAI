import re

def extract_action_items(data):
    actions = []

    for item in data:
        text = item["text"]

        if re.search(r"\b(will|need to|should|assign|take care)\b", text.lower()):
            actions.append({
                "speaker": item["speaker"],
                "task": text
            })

    return actions