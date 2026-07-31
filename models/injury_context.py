import json


INJURY_FILE = "data/active_injuries.json"


def load_context():

    with open(INJURY_FILE) as f:
        return json.load(f)




def get_priority(text):

    context = load_context()

    text = text.lower()


    aliases = {

        "right clavicle": [
            "clavicle",
            "collarbone"
        ],

        "right ribs": [
            "rib",
            "ribs",
            "thorax",
            "chest trauma",
            "fracture"
        ],

        "chest wall": [
            "chest wall",
            "thorax",
            "chest"
        ],

        "shoulder girdle": [
            "shoulder"
        ],

        "scapula": [
            "scapula"
        ],

        "humerus": [
            "humerus",
            "upper arm"
        ]

    }


    for injury in context["injuries"]:

        region = injury["region"]

        for alias in aliases.get(region, []):

            if alias in text:

                return {

                    "region": region,

                    "priority":
                        injury["priority"],

                    "status":
                        injury["status"]

                }


    return {

        "region": "unknown",

        "priority": "low",

        "status": "not linked"

    }

def recommended_models(priority):

    if priority == "critical":

        return [

            "fracture",
            "registration",
            "ribs",
            "scapula",
            "humerus"

        ]


    if priority == "high":

        return [

            "fracture",
            "registration",
            "scapula",
            "humerus"

        ]


    if priority == "medium":

        return [

            "fracture"

        ]


    return []



def analyse(description):

    result = get_priority(description)

    result["models"] = recommended_models(
        result["priority"]
    )

    return result
