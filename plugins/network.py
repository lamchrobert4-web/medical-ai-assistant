import os

COMMAND = "network"
DESCRIPTION = "Network information"
VERSION = "1.0"

def run(args=None):

    print("\nHostname")
    os.system("hostname")

    print("\nIP Address")
    os.system("hostname -I")

    print("\nInternet test")
    os.system("ping -c 1 8.8.8.8")
