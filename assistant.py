import getpass
import platform

import commands
from apps import firefox, geany, terminal
from commands import execute, help, register
from logger import history, log
from plugin_loader import list_plugins, load_plugins, plugin_count
from system import cpu, disk, git, info, ls, memory, pwd, status, top_memory, uptime
from utils import clear, date
from version import show_version

VERSION = "3.2"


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
register("ls", ls, "List directory")
register("pwd", pwd, "Print work directory")
register("cpu", cpu, "Show CPU information")
register("geany", geany, "Open Geany editor")
register("system", info, "help")
register("uptime", uptime, "Time")
register("top", top_memory, "Heavy processes")
register("status", status, "Show system status")
register("version", show_version, "Show assistant version")
register("firefox", firefox, "Internet browser")
register("terminal", terminal, "System Terminal")
register("date", date, "Show current date and time")
register("history", history, "Show command history")
register("clear", clear, "Clear the screen")
# ~ register("eclipse", eclipse, "Show solar eclipses")


def banner():
    print(BLUE + "=" * 50 + RESET)
    print(GREEN + f" Debian Personal Assistant v{VERSION}" + RESET)
    print(BLUE + "=" * 50 + RESET)

    print(f"{YELLOW}Hello, {getpass.getuser()}!{RESET}")
    print(f"OS      : {platform.system()} {platform.release()}")
    print(f"Python  : {platform.python_version()}")
    print(f"Plugins : {plugin_count()}")

    print(BLUE + "=" * 50 + RESET)


load_plugins(register)
print()
print(f"{len(commands.commands)} commands available")
print()
print("Type 'help' for commands.")
register("plugins", list_plugins, "Show installed plugins")

banner()
print("Debian Assistant")
print("Type help or exit")


while True:

    cmd = input(f"{BLUE}assistant>{RESET} ").strip().lower()

    if not cmd:
        continue

    log(cmd)

    parts = cmd.split()
    command = parts[0]
    args = parts[1:]

    # ~ print(f"DEBUG cmd='{cmd}', command='{command}', args={args}")

    if command == "exit":
        break

    elif command == "help":
        help()

    else:
        execute(command, args)
