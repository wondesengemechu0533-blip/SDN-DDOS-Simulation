
# Main SDN DDoS Detection and Mitigation Simulation

from topology import show_topology
from traffic_analysis import analyze_traffic
from sliding_window import detect_sliding_window_attack
from automatic_mitigation import mitigate_attack
from routing_metrics import compare_routing
from routing_throughput import compare_throughput
from routing_packet_loss import compare_packet_loss


def main():

    print("=" * 45)
    print("SDN DDoS DETECTION AND MITIGATION")
    print("=" * 45)

    # 1. Network Topology
    print("\n1. NETWORK TOPOLOGY")
    show_topology()

    # 2. Traffic Analysis
    print("\n2. TRAFFIC ANALYSIS")
    normal, attack, total = analyze_traffic()

    # 3. DDoS Detection
    print("\n3. SLIDING WINDOW DDOS DETECTION")
    attack_detected = detect_sliding_window_attack()

    # 4. Automatic Mitigation
    print("\n4. AUTOMATIC DDOS MITIGATION")
    blocked, remaining = mitigate_attack(
        attack_detected, attack
    )

    # 5. Routing Latency
    print("\n5. ROUTING LATENCY COMPARISON")
    reactive_latency, shortest_latency = compare_routing()

    # 6. Routing Throughput
    print("\n6. ROUTING THROUGHPUT COMPARISON")
    reactive_throughput, shortest_throughput = compare_throughput()

    # 7. Routing Packet Loss
    print("\n7. ROUTING PACKET LOSS COMPARISON")
    reactive_loss, shortest_loss = compare_packet_loss()

    # Final Result
    print("\n8. FINAL RESULT")

    if (shortest_latency < reactive_latency
            and shortest_throughput > reactive_throughput
            and shortest_loss < reactive_loss):
        print("Shortest Path Routing performs better in this simulation.")
    else:
        print("Routing methods have mixed results.")

    print("\nSIMULATION COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    main()
