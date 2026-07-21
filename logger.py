from datetime import datetime

LOGFILE = "logs/assistant.log"


def log(command):
    with open(LOGFILE, "a") as f:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{now}  {command}\n")


def history():
    try:
        with open(LOGFILE, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No history yet.")
