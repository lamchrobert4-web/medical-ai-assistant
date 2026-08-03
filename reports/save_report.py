import json

import json
import os


def save_json_report(response):

    os.makedirs("data/reports", exist_ok=True)

    study = response.get("study")

    filename = f"data/reports/study_{study}.json"

    with open(filename, "w") as f:
        json.dump(
            response,
            f,
            indent=2
        )

    return filename


def save_text_report(response):

    os.makedirs("data/reports", exist_ok=True)

    study = response.get("study")

    filename = f"data/reports/study_{study}.txt"

    with open(filename, "w") as f:
        f.write(
            response.get("report", "")
        )

    return filename


