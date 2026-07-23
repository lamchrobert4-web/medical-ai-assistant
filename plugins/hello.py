# import getpass

# def hello():
    # user = getpass.getuser()

    # print("=" * 40)
    # print(f"Hello, {user}!")
    # print("Welcome to Debian Personal Assistant.")
    # print("=" * 40)

COMMAND = "hello"
DESCRIPTION = "Say hello to the user"
VERSION = "1.0"

def run(args=None):
    import getpass
    print(f"Hello {getpass.getuser()}!")
