# SDN DDoS Project Summary

normal_packets = 275
attack_packets = 8000
blocked_packets = 8000
throughput = 55.0
latency = 15.0
packet_loss = 96.68

print("SDN DDoS SIMULATION SUMMARY")
print("---------------------------")
print("Normal Traffic:", normal_packets)
print("Attack Traffic:", attack_packets)
print("Blocked Packets:", blocked_packets)
print("Throughput:", throughput, "packets/sec")
print("Average Latency:", latency, "ms")
print("Packet Loss:", packet_loss, "%")
print("---------------------------")
print("Simulation Completed!")