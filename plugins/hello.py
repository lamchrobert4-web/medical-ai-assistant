import getpass

def hello():
    user = getpass.getuser()

    print("=" * 40)
    print(f"Hello, {user}!")
    print("Welcome to Debian Personal Assistant.")
    print("=" * 40)
