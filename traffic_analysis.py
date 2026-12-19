# Traffic Analysis

normal_packets = 275
attack_packets = 8000

def analyze_traffic():
    total_packets = normal_packets + attack_packets

    print("TRAFFIC ANALYSIS")
    print("----------------")
    print("Normal Packets:", normal_packets)
    print("Attack Packets:", attack_packets)
    print("Total Packets:", total_packets)

    print("----------------")
    print("Attack Traffic is much higher than Normal Traffic.")

    return normal_packets, attack_packets, total_packets


if __name__ == "__main__":
    analyze_traffic()