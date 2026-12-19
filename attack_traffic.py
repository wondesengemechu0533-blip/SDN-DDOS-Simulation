import random

# Legitimate traffic
def normal_traffic():
    clients = [f"h{i}" for i in range(1, 7)]

    traffic = [
        random.choice(clients)
        for _ in range(100)
    ]

    return traffic

# Simulated attack traffic
def attack_traffic():
    attackers = [f"h{i}" for i in range(7, 11)]

    traffic = [
        random.choice(attackers)
        for _ in range(500)
    ]

    return traffic

normal = normal_traffic()
attack = attack_traffic()

print("NORMAL TRAFFIC:", len(normal))
print("ATTACK TRAFFIC:", len(attack))
print("TOTAL TRAFFIC:", len(normal) + len(attack))