# End-to-End Latency Calculation

packet_delays = [10, 15, 20, 12, 18]

total_delay = sum(packet_delays)

average_latency = total_delay / len(packet_delays)

print("LATENCY ANALYSIS")
print("----------------")
print("Packet Delays:", packet_delays)
print("Average Latency:", average_latency, "ms")