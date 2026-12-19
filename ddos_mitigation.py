
from attack_traffic import normal_traffic, attack_traffic
from entropy_detection import calculate_entropy


def run_mitigation():
    normal = normal_traffic()
    attack = attack_traffic()

    normal_entropy = calculate_entropy(normal)
    attack_entropy = calculate_entropy(attack)

    print("\nSDN DDOS MITIGATION")
    print("-------------------")

    print("Normal Traffic:", len(normal))
    print("Attack Traffic:", len(attack))
    print("Normal Entropy:", round(normal_entropy, 3))
    print("Attack Entropy:", round(attack_entropy, 3))

    if attack_entropy < normal_entropy:
        print("\nAttack detected!")
        print("Applying simulated mitigation...")

        blocked_packets = len(attack)
        allowed_packets = len(normal)

        print("Blocked Attack Records:", blocked_packets)
        print("Allowed Normal Records:", allowed_packets)
        print("Attack Successfully Mitigated!")
    else:
        print("\nNo attack detected.")
        print("All Traffic Allowed.")

if __name__ == "__main__":
    run_mitigation()
