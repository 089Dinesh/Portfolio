print("Now Playing - Ordinary ❤️")
import time
import sys

RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'

lyrics = [
    (RED, "You're takin' me out of the ordinary", 0.08),
    (GREEN, "I want you layin' me down 'til we're dead and buried", 0.1),
    (YELLOW, "On the edge of your knife, stayin' drunk on your vine", 0.07),
    (BLUE, "The angels up in the clouds are jealous, knowin' we found", 0.08),
    (MAGENTA, "Somethin' so out of the ordinary", 0.10),
    (CYAN, "You got me kissin' the ground of your sanctuary", 0.1),
    (RED, "Shatter me with your touch, oh Lord, return me to dust", 0.1),
    (RESET, "The angels up in the clouds are jealous, knowin' we found", 0.1),
]

def animate_text(color, text, delay):
    for char in text:
        sys.stdout.write(color + char + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def main():
    for color, line, delay in lyrics:
        animate_text(color, line, delay)

if __name__ == "__main__":
    main()
