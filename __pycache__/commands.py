

commands = {}

def register(name, func):
    commands[name] = func

def execute(cmd):

    if cmd in commands:
        commands[cmd]()
    else:
        print("Unknown command:", cmd)
