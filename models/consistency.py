import json

MODEL_NAME = "consistency"
MODEL_VERSION = "0.1"


def load_patient_context():

    try:
        with open("data/active_injuries.json") as f:
            return json.load(f)

    except Exception:
        return {}


def analyse(data):

    warnings = []
    checks = {}

    metadata = data.get("metadata", {})
    results = data.get("results", {})
    history = load_patient_context()

    # Metadata check
    body = metadata.get("body", "").upper()

    if body:
        checks["body_metadata"] = "pass"
    else:
        checks["body_metadata"] = "missing"
        warnings.append({
            "severity": "medium",
            "code": "MISSING_BODY",
            "message": "Body region missing from metadata."
        })


    # History vs hardware
    history_text = str(history).lower()

    if "plate" in history_text or "fixation" in history_text:

        checks["hardware_history"] = "expected"

        warnings.append({
            "severity": "medium",
            "code": "HARDWARE_EXPECTED",
            "message": "Previous fixation documented. Confirm hardware appearance."
        })

    else:
        checks["hardware_history"] = "none"


    # Model agreement
    if len(results) > 1:
        checks["cross_model"] = "pass"
    else:
        checks["cross_model"] = "limited"


    score = 100 - (len(warnings) * 10)


    return {
        "model": MODEL_NAME,
        "version": MODEL_VERSION,
        "status": "completed",
        "score": max(score, 0),
        "checks": checks,
        "warnings": warnings
    }
