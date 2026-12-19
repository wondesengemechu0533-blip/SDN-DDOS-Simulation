import matplotlib.pyplot as plt

methods = ["Reactive Routing", "Shortest Path"]

throughput = [2397.26, 2694.88]
packet_loss = [20, 10]
latency = [25, 15]

plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.bar(methods, throughput)
plt.title("Throughput")
plt.ylabel("Packets/sec")
plt.xticks(rotation=15)

plt.subplot(1, 3, 2)
plt.bar(methods, packet_loss)
plt.title("Packet Loss")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=15)

plt.subplot(1, 3, 3)
plt.bar(methods, latency)
plt.title("Latency")
plt.ylabel("Milliseconds")
plt.xticks(rotation=15)

plt.tight_layout()
plt.show()