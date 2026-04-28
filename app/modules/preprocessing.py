import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text

def preprocess_data(data):
    for item in data:
        item["clean_text"] = clean_text(item["text"])
    return data