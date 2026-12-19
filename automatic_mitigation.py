from ddos_detection import detect_attack, attack_packets

def mitigate_attack(attack_detected, attack_count=attack_packets):
    print("\nAUTOMATIC MITIGATION")
    print("--------------------")

    if attack_detected:
        print("DDoS Attack Detected!")
        print("Blocking Attack Traffic...")
        blocked_packets = attack_count
    else:
        print("No DDoS Attack Detected.")
        print("Allowing Traffic...")
        blocked_packets = 0

    remaining_packets = attack_count - blocked_packets

    print("Blocked Packets:", blocked_packets)
    print("Remaining Packets:", remaining_packets)

    if attack_detected:
        print("Attack Successfully Mitigated!")
    else:
        print("Normal Traffic Allowed Successfully!")

    return blocked_packets, remaining_packets


if __name__ == "__main__":
    result = detect_attack()
    mitigate_attack(result)