import requests

COMMAND = "weather"
DESCRIPTION = "Current weather"
VERSION = "1.0"

def run(args=None):
    if args:
        city = " ".join(args)
    else:
        city = "Slough"

    print(f"Weather for {city}")

    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            print(response.text)
        else:
            print("Weather service unavailable.")

    except Exception as e:
        print("Error:", e)
