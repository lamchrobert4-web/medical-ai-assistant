import os

COMMAND = "doctor"
DESCRIPTION = "System diagnostics"
VERSION = "1.0"

def run(args=None):

    print("=" * 40)
    print("SYSTEM CHECK")
    print("=" * 40)

    print("\nMemory")
    os.system("free -h")

    print("\nDisk")
    os.system("df -h /")

    print("\nPython")
    os.system("python3 --version")

    print("\nGit")
    os.system("git --version")
