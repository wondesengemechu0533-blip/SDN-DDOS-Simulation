
import time
import random

# Simulate packet transmission
def measure_performance(total_packets, lost_packets, delay_ms):

    start_time = time.time()

    received_packets = total_packets - lost_packets

    # Simulated transmission delay
    time.sleep(0.2)

    elapsed_time = time.time() - start_time

    throughput = received_packets / elapsed_time

    packet_loss = (lost_packets / total_packets) * 100

    latency = delay_ms

    return throughput, packet_loss, latency


total_packets = 600

reactive = measure_performance(600, 120, 25)
shortest = measure_performance(600, 60, 15)

print("NETWORK PERFORMANCE COMPARISON")
print("--------------------------------")

print("\nReactive Routing")
print("Throughput:", round(reactive[0], 2), "packets/sec")
print("Packet Loss:", reactive[1], "%")
print("Latency:", reactive[2], "ms")

print("\nShortest Path Routing")
print("Throughput:", round(shortest[0], 2), "packets/sec")
print("Packet Loss:", shortest[1], "%")
print("Latency:", shortest[2], "ms")
