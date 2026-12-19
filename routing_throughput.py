
# Routing Throughput Comparison

reactive_throughput = 80
shortest_path_throughput = 100


def compare_throughput():
    print("ROUTING THROUGHPUT COMPARISON")
    print("-----------------------------")

    print("Reactive Routing:",
          reactive_throughput, "packets/sec")

    print("Shortest Path Routing:",
          shortest_path_throughput, "packets/sec")

    if shortest_path_throughput > reactive_throughput:
        print("Shortest Path has higher throughput.")
    else:
        print("Reactive Routing has higher throughput.")

    return reactive_throughput, shortest_path_throughput


if __name__ == "__main__":
    compare_throughput()
