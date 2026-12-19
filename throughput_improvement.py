reactive = 80
shortest_path = 100

improvement = (
    (shortest_path - reactive) / reactive
) * 100

print("THROUGHPUT IMPROVEMENT")
print("----------------------")
print("Improvement:", round(improvement, 2), "%")