import sys
import time


def function_lirik():
    lirik = [
        ("I still think of you too", 0.07),
        ("if only you knew", 0.07),
        ("when i'm feeling a bit down and i wanna pull through", 0.08),
        ("i look over your photograph and i think how much i miss you", 0.08),
        ("I MISS YOU", 0.1),
        ("............", 0.09),
        ("I wish I knew where I was", 0.07),
        ("'Cause I don't have a clue", 0.07),
        ("I just need to work out some way of getting me to you", 0.08),
        ("'Cause I will never find love like ours out here", 0.07),
        ("In a million years", 0.07),
        ("A million years", 0.1),
    ]

    delay = [1, 1, 1, 1, 1, 1.1, 1, 1, 1, 1, 1, 1]
    print("\n'Location Unknown ◐ (feat. BEKA) (Brooklyn Session) - HONNE'")
    for i, (lirik_lagu, delay_karakter) in enumerate(lirik):
        for char in lirik_lagu:
            print(char, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print('')
    print("-DIVZY")


function_lirik()