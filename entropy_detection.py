
import math
from collections import Counter

from attack_traffic import normal_traffic, attack_traffic


def calculate_entropy(traffic):
    counts = Counter(traffic)
    total = len(traffic)

    if total == 0:
        return 0

    entropy = 0

    for count in counts.values():
        probability = count / total
        entropy -= probability * math.log2(probability)

    return entropy


def detect_entropy_attack():
    normal = normal_traffic()
    attack = attack_traffic()

    normal_entropy = calculate_entropy(normal)
    attack_entropy = calculate_entropy(attack)

    print("\nENTROPY-BASED DDoS DETECTION")
    print("---------------------------")
    print("Normal Entropy:", round(normal_entropy, 3))
    print("Attack Entropy:", round(attack_entropy, 3))

    if attack_entropy < normal_entropy:
        print("Possible DDoS Attack Detected!")
        return True
    else:
        print("No clear DDoS entropy signal detected.")
        return False


if __name__ == "__main__":
    detect_entropy_attack()
