import os

commands = {}


def register(name, func, description=""):
    commands[name] = {"function": func, "description": description}


def execute(name, args=None):
    if name in commands:
        commands[name]["function"](args or [])
    else:
        print(f"Unknown command: {name}")


def help():
    categories = {
        "SYSTEM": [
            "cpu",
            "memory",
            "disk",
            "uptime",
            "doctor",
            "status",
        ],
        "NETWORK": [
            "network",
            "weather",
        ],
        "DEVELOPMENT": [
            "python",
            "java",
            "git",
            "build",
            "clean",
        ],
        "TOOLS": [
            "calc",
            "backup",
        ],
        "GENERAL": [
            "plugins",
            "history",
            "version",
            "hello",
        ],
    }

    print("\nAvailable commands:\n")

    shown = set()

    for category, items in categories.items():

        available = [cmd for cmd in items if cmd in commands]

        if available:
            print(category)
            print("-" * len(category))

            for cmd in available:
                print(f"{cmd:12} " f"{commands[cmd]['description']}")

                shown.add(cmd)

            print()

    # Show commands not yet categorised
    others = [cmd for cmd in sorted(commands) if cmd not in shown]

    if others:
        print("OTHER")
        print("-" * 5)

        for cmd in others:
            print(f"{cmd:12} " f"{commands[cmd]['description']}")


def run(args=None):
    os.system("python3 --version")
    os.system("pip3 --version")
