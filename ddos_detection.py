normal_packets = 275
attack_packets = 8000
threshold = 1000

def detect_attack():
    print("DDoS DETECTION")
    print("----------------")

    total_packets = normal_packets + attack_packets

    print("Normal Packets:", normal_packets)
    print("Attack Packets:", attack_packets)
    print("Total Packets:", total_packets)

    if attack_packets > threshold:
        print("WARNING: DDoS Attack Detected!")
        return True
    else:
        print("Normal Traffic Detected.")
        return False

if __name__ == "__main__":
    detect_attack()
