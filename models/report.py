import json
from datetime import datetime


MODEL_NAME = "trauma_report"
MODEL_VERSION = "0.1"


def load_patient_context():

    with open("data/active_injuries.json") as f:
        return json.load(f)



def create_report(result):

    context = load_patient_context()

    report = {

        "model": MODEL_NAME,

        "version": MODEL_VERSION,

        "created":
            datetime.now().isoformat(),

        "patient_id":
            context["patient_id"],

        "clinical_context":
            [],

        "analysis":
            result

    }


    for injury in context["injuries"]:

        report["clinical_context"].append({

            "region":
                injury["region"],

            "status":
                injury["status"],

            "priority":
                injury["priority"]

        })


    return report


def save_report(result, filename=None):

    if filename is None:
        study = result.get("study", "unknown")
        filename = f"data/reports/study_{study}.json"

    report = create_report(result)

    print("SAVING REPORT FILE:", filename)

    with open(filename, "w") as f:

        json.dump(
            report,
            f,
            indent=4
        )

    return report

