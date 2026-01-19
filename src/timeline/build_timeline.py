import json

def build_timeline(raw_extraction: str):
    # Expecting LLM JSON-like output
    try:
        timeline = json.loads(raw_extraction)
    except:
        timeline = []

    return sorted(timeline, key=lambda x: x.get("age", 0))
