from datetime import datetime

LOGFILE = "logs/assistant.log"


def log(command):
    with open(LOGFILE, "a") as f:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{now}  {command}\n")


def history(args=None):

    with open("logs/history.log") as f:
        lines = f.readlines()

    if args:
        if args[0].isdigit():
            lines = lines[-int(args[0]) :]

    for line in lines:
        print(line.rstrip())
