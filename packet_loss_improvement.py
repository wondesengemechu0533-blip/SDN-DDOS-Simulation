reactive_loss = 20
shortest_path_loss = 10

reduction = (
    (reactive_loss - shortest_path_loss)
    / reactive_loss
) * 100

print("PACKET LOSS REDUCTION")
print("---------------------")
print("Reduction:", round(reduction, 2), "%")