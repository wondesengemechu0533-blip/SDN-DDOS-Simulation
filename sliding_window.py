
# True Sliding Window Entropy Detection

import math
from collections import Counter

WINDOW_SIZE = 50
STEP_SIZE = 10
THRESHOLD = 0.60
REQUIRED_WINDOWS = 2


def calculate_entropy(sources):
    counts = Counter(sources)
    total = len(sources)

    entropy = 0

    for count in counts.values():
        probability = count / total
        entropy -= probability * math.log2(probability)

    return entropy


# Simulated traffic
traffic = (
    ["h1", "h2", "h3", "h4", "h5"] * 10
    + ["h7"] * 100
)


def detect_sliding_window_attack():

    low_entropy_windows = 0
    detected = False

    print("TRUE SLIDING WINDOW DETECTION")
    print("-----------------------------")

    for start in range(0, len(traffic) - WINDOW_SIZE + 1, STEP_SIZE):

        window = traffic[start:start + WINDOW_SIZE]

        entropy = calculate_entropy(window)

        print(
            "Window:", start // STEP_SIZE + 1,
            "| Packets:", start + 1, "-", start + WINDOW_SIZE,
            "| Entropy:", round(entropy, 2)
        )

        if entropy < THRESHOLD:
            low_entropy_windows += 1
        else:
            low_entropy_windows = 0

        if low_entropy_windows >= REQUIRED_WINDOWS:
            print("\nDDoS ATTACK DETECTED!")
            detected = True
            break

    print("-----------------------------")
    print("Detection Completed!")

    return detected


if __name__ == "__main__":
    detect_sliding_window_attack()
