def calculate_score(summary, action_items, useless, speaker_analysis):
    useful_ratio = max(100 - (len(useless) * 5), 0)

    return {
        "useful_talk_score": useful_ratio,
        "num_action_items": len(action_items),
        "num_speakers": len(speaker_analysis),
        "meeting_rating": "Good" if useful_ratio > 60 else "Average"
    }