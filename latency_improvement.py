reactive_latency = 26
shortest_path_latency = 16

improvement = (
    (reactive_latency - shortest_path_latency)
    / reactive_latency
) * 100

print("LATENCY IMPROVEMENT")
print("-------------------")
print("Improvement:", round(improvement, 2), "%")