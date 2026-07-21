from apps import firefox, geany, terminal
from commands import execute, register
from logger import history, log
from plugin_loader import list_plugins, load_plugins
from system import cpu, disk, info, memory, pwd, status, top_memory, uptime
from utils import date
from version import show_version

VERSION = "3.0"


print("=" * 40)
print(f" Debian Personal Assistant v{VERSION}")
print("=" * 40)


GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

register("version", show_version, "Show assistant version")
register("memory", memory, "Show RAM usage")
register("disk", disk, "Show disk usage")
register("pwd", pwd, "Print work directory")
register("cpu", cpu, "Show CPU information")
register("geany", geany, "Open Geany editor")
register("system", info, "help")
register("uptime", uptime, "Time")
register("top", top_memory, "Heavy processes")
# ~ register("calc", calc, "Calculatot")
register("status", status, "Show system status")
register("version", show_version, "Show assistant version")
register("firefox", firefox, "Internet browser")
register("terminal", terminal, "System Terminal")
register("date", date, "Show current date and time")
register("history", history, "Show command history")


load_plugins(register)
register("plugins", list_plugins, "Show installed plugins")

print("Debian Assistant")
print("Type help or exit")


while True:

    cmd = input("assistant> ").strip().lower()
    log(cmd)

    if cmd == "exit":
        break

    elif cmd == "help":

        print("\nAvailable commands:\n")

        from commands import commands

        for c in sorted(commands):
            print(c)

    else:

        execute(cmd)
