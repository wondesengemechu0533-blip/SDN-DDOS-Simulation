
# Routing Packet Loss Comparison

reactive_loss = 20
shortest_path_loss = 10


def compare_packet_loss():
    print("PACKET LOSS COMPARISON")
    print("----------------------")

    print("Reactive Routing:",
          reactive_loss, "%")

    print("Shortest Path Routing:",
          shortest_path_loss, "%")

    if shortest_path_loss < reactive_loss:
        print("Shortest Path has lower packet loss.")
    else:
        print("Reactive Routing has lower packet loss.")

    return reactive_loss, shortest_path_loss


if __name__ == "__main__":
    compare_packet_loss()
