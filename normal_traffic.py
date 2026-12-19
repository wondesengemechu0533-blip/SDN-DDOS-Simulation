import random

clients = [f"h{i}" for i in range(1, 7)]
servers = ["h11", "h12"]

print("NORMAL TRAFFIC SIMULATION")
print("-------------------------")

total_packets = 0

for i in range(10):
    client = random.choice(clients)
    server = random.choice(servers)

    packets = random.randint(10, 50)
    total_packets += packets

    print(client, "sends", packets, "packets to", server)

print("-------------------------")
print("Total Packets:", total_packets)
print("Normal Traffic Completed!")