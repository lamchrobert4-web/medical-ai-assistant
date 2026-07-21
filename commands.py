commands = {}


def register(name, func, description=""):
    commands[name] = {"function": func, "description": description}


def execute(name):
    if name in commands:
        commands[name]["function"]()
    else:
        print(f"Unknown command: {name}")


def help():
    print("\nAvailable commands:\n")

    for cmd in sorted(commands):
        print(f"{cmd:12} {commands[cmd]['description']}")
