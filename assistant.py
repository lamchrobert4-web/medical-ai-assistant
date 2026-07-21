VERSION = "2.2"
print("=" * 40)
print(f" Debian Personal Assistant v{VERSION}")
print("=" * 40)

from commands import register, execute
from system import info, memory, disk, cpu, uptime, top_memory, pwd, ls
from apps import geany, firefox, terminal

GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

register("system", info)
register("memory", memory)
register("disk", disk)
register("cpu", cpu)
register("uptime", uptime)
register("top", top_memory)
# ~ register("calc", calc)

register("geany", geany)
register("firefox", firefox)
register("terminal", terminal)

print("Debian Assistant")
print("Type help or exit")

while True:

    cmd = input("assistant> ").strip().lower()

    if cmd == "exit":
        break

    elif cmd == "help":

        print("\nAvailable commands:\n")

        from commands import commands

        for c in sorted(commands):
            print(c)

    else:

        execute(cmd)
