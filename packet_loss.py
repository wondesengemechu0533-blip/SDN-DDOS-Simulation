# Packet Loss Calculation

total_packets = 8275
lost_packets = 8000

packet_loss = (lost_packets / total_packets) * 100

print("PACKET LOSS ANALYSIS")
print("--------------------")
print("Total Packets:", total_packets)
print("Lost Packets:", lost_packets)
print("Packet Loss:", round(packet_loss, 2), "%")