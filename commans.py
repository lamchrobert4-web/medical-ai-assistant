commands = {}

def register(name, func):
    commands[name] = func

def execute(command):
    if command in commands:
        commands[command]()
    else:
        print(f"Unknown command: {command}")
        print("Type 'help' to see available commands.")


