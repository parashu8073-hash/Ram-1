import time
import sys

def print_lyrics():
    lyrics = [
        "Baato-baato me hi, khwabo-khwano me hi were qareeb hai tu",
        "Teri talab mujhko, teri talab, jaana, ho to kabhi ru-ba-ru",
        "Shor sharaba jo seene me hai mere, kaise bayaan mai karu?",
        "Haal jo mere hai, mai kis ko batau?",
        "Mere sahiba, dil na kiraaye ka, thoda to sambhala na",
        "Nazuk hai yen, toot jaata hai",
        "Sahiba, neende-veende aaye na,",
        "raate kaati jaaye na",
        "Tere hi khayal din-rain aata hai"
    ]
    
    delays = [2.0, 1.8, 2.1, 2.4, 1.7, 2.0, 2.0, 1.7, 1.8]

    print("\nNow Playing - sahiba\n")
    time.sleep(1.4)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.1)
        print()
        time.sleep(delays[i])

print_lyrics()