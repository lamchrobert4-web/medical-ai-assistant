import json
import os

COMMAND = "eclipse"
DESCRIPTION = "Show solar eclipses"
VERSION = "1.0"


def run(args=None):

    filename = "data/eclipses.json"

    with open(filename) as file:
        eclipses = json.load(file)

    if args and args[0] == "next":
        eclipses = eclipses[:1]

    print("\nSolar Eclipses")
    print("-" * 40)

    for eclipse in eclipses:
        print("Date:", eclipse["date"])
        print("Type:", eclipse["type"])
        print("Location:", eclipse["location"])
        print("Start:", eclipse["start"])
        print("Maximum:", eclipse["maximum"])
        print("End:", eclipse["end"])
        print()

    print("DEBUG args =", args)
        
