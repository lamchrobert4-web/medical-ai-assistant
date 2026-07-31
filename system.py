import os
import platform
import subprocess


def info(args=None):
    print("\n===== SYSTEM =====")
    print("OS       :", platform.system())
    print("Release  :", platform.release())
    print("Machine  :", platform.machine())
    print("Python   :", platform.python_version())


def memory(args=None):
    print("\n===== MEMORY =====")
    os.system("free -h")


# def top_memory():
# print("\n===== TOP MEMORY PROCESSES =====")
# os.system("ps aux --sort=-%mem | head -10")


def status(args=None):
    print("=" * 40)
    print("SYSTEM STATUS")
    print("=" * 40)

    print("\nMemory:")
    os.system("free -h")

    print("\nDisk:")
    os.system("df -h /")

    print("\nUptime:")
    os.system("uptime")


def top_memory(args=None):
    print("\n===== TOP MEMORY PROCESSES =====\n")

    subprocess.run(
        "ps -eo pid,%mem,%cpu,comm --sort=-%mem | head -15",
        shell=True,
    )

    print("\nPress Enter to continue...")
    input()


def disk(args=None):
    print("\n===== DISK =====")
    os.system("df -h")


def cpu(args=None):
    print("\n===== CPU =====")
    os.system("lscpu")


def uptime(args=None):
    print("\n===== UPTIME =====")
    os.system("uptime")


def pwd(args=None):
    print("\nCurrent directory:")
    print(os.getcwd())


def ls(args=None):
    print("\n==List Current directory:==")
    for item in sorted(os.listdir(".")):
        print(item)


def git(args=None):
    print("\nL==status git-hub:==")
    for item in sorted(os.git(".")):
        print(item)
