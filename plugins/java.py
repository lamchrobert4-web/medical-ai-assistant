import os

COMMAND = "java"
DESCRIPTION = "Java information"
VERSION = "1.0"


def run(args=None):
    os.system("java -version")
    os.system("javac -version")
