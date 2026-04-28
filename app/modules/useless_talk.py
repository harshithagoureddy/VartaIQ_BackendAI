FILLERS = ["umm", "uh", "yeah", "okay", "hmm"]

def detect_useless_talk(data):
    useless = []

    for item in data:
        text = item["text"].lower()

        if any(f in text for f in FILLERS) or len(text.split()) < 3:
            useless.append(item)

    return useless