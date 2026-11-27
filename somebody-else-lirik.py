
import time
import os

os.system("cls" if os.name == "nt" else "clear")

lyrics = [
    "Somebody Else - The 1975",
    "",
    "No, I don't want your body",
    "But I hate to think about you with somebody else",
    "Our love has gone cold",
    "You're intertwining your soul with somebody else",
    "",
    "I'm still thinking about the days we had...",
    "While you're moving on like nothing happened.",
    "",
    "No, I don't want to look back",
    "But the memories keep pulling me in."
]

for line in lyrics:
    print()

    for char in line:
        print(char, end="", flush=True)
        time.sleep(0.055)

    time.sleep(1.3)

print("\n\n--- end ---")
