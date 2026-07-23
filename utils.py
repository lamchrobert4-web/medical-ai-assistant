import os
from datetime import datetime


def date():
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


def clear():
    os.system("clear")
