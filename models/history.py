# models/history.py

MODEL_NAME = "history"
MODEL_VERSION = "0.1"


def analyse(data):

    history = data.get("history", {})

    timeline = []

    surgery = history.get("surgery")

    if surgery:
        timeline.append({
            "event": "surgery",
            "date": surgery.get("date"),
            "status": (
                "date available"
                if surgery.get("date")
                else "date unknown"
            ),
            "details": surgery.get("procedures", [])
        })

    injury = history.get("injury")

    if injury:
        timeline.append({
            "event": "injury",
            "date": injury.get("date"),
            "status": (
                "date available"
                if injury.get("date")
                else "date unknown"
            ),
            "details": injury.get("description")
        })

    symptoms = history.get("symptoms")

    if symptoms:
        timeline.append({
            "event": "current symptoms",
            "details": symptoms
        })

    return {
        "model": MODEL_NAME,
        "version": MODEL_VERSION,
        "status": "completed",
        "timeline": timeline
    }
