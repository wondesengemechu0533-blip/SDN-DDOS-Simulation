import networkx as nx

class SDNController:

    def __init__(self):
        self.network = nx.Graph()

        self.network.add_edges_from([
            ("S1", "S2"),
            ("S1", "S3"),
            ("S2", "S4"),
            ("S3", "S5"),
            ("S4", "S6"),
            ("S5", "S6")
        ])

    def show_network(self):
        print("SDN CONTROLLER STARTED")
        print("----------------------")
        print("Switches:", list(self.network.nodes))

    def find_route(self, source, destination):
        try:
            path = nx.shortest_path(
                self.network, source, destination
            )
            print("Selected Route:", path)

        except nx.NetworkXNoPath:
            print("No route available")

if __name__ == "__main__":
    controller = SDNController()

    controller.show_network()

    controller.find_route("S1", "S6")