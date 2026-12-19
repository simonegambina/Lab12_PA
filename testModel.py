from model.model import Model

m = Model()

m.build_weighted_graph(2000)

print(f"Numero nodi: {m.G.number_of_nodes()}")
print(f"Numero archi: {m.G.number_of_edges()}")

min_p, max_p = m.get_edges_weight_min_max()

print(f"Peso minimo: {min_p:.2f}")
print(f"Peso massimo: {max_p:.2f}")

minori, maggiori = m.count_edges_by_threshold(40)

print(f"Archi minori: {minori}")
print(f"Archi maggiori: {maggiori}")

cammino = m.get_cammino_minimo_nx(40)

print("Cammino minimo:")

for i in range(len(cammino) - 1):
    u = cammino[i]
    v = cammino[i + 1]

    peso = m.G[u][v]["weight"]

    print(f"{u} --> {v} [peso: {peso:.2f}]")

cammino = m.get_cammino_minimo_ricorsivo(40)

print("\nCammino minimo ricorsivo:")

for i in range(len(cammino) - 1):
    u = cammino[i]
    v = cammino[i + 1]

    peso = m.G[u][v]["weight"]

    print(f"{u} --> {v} [peso: {peso:.2f}]")