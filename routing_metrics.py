
# Routing Metrics Comparison

reactive_latency = [25, 27, 24, 26, 28]
shortest_path_latency = [15, 17, 14, 16, 18]


def compare_routing():
    reactive_average = sum(reactive_latency) / len(reactive_latency)
    shortest_average = sum(shortest_path_latency) / len(shortest_path_latency)

    print("ROUTING METRICS COMPARISON")
    print("--------------------------")

    print("Reactive Routing Average:",
          reactive_average, "ms")

    print("Shortest Path Average:",
          shortest_average, "ms")

    if shortest_average < reactive_average:
        print("Shortest Path has lower average latency.")
    else:
        print("Reactive Routing has lower average latency.")

    return reactive_average, shortest_average


if __name__ == "__main__":
    compare_routing()
