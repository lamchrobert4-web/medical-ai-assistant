import os
from datetime import datetime

COMMAND = "backup"
DESCRIPTION = "Backup the assistant"
VERSION = "1.0"

def run(args=None):
    today = datetime.now().strftime("%Y-%m-%d")

    source = os.path.expanduser("~/projects/assistant")
    dest = os.path.expanduser(
        f"~/projects/backups/assistant_{today}"
    )

    os.makedirs(os.path.dirname(dest), exist_ok=True)

    os.system(f'cp -r "{source}" "{dest}"')

    print(f"Backup created:\n{dest}")
