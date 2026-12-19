reactive_score = 0
shortest_score = 0

# Compare latency
if 16 < 26:
    shortest_score += 1
else:
    reactive_score += 1

# Compare throughput
if 100 > 80:
    shortest_score += 1
else:
    reactive_score += 1

# Compare packet loss
if 10 < 20:
    shortest_score += 1
else:
    reactive_score += 1

print("OVERALL ROUTING RESULT")
print("----------------------")
print("Reactive Score:", reactive_score)
print("Shortest Path Score:", shortest_score)

if shortest_score > reactive_score:
    print("Winner: Shortest Path Routing")
else:
    print("Winner: Reactive Routing")