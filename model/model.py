import networkx as nx
from database.dao import DAO
from itertools import combinations


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._idMap = {}

        self._magazzini = DAO.get_magazzini()

        for m in self._magazzini:
            self._idMap[m.id] = m

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()

        rotte = DAO.get_rotte(year)

        fattori = {
            "autostrada": 1,
            "statale": 1.5,
            "sterrata": 2
        }

        for r in rotte:
            m1 = self._idMap[r.id_magazzino1]
            m2 = self._idMap[r.id_magazzino2]

            peso = r.distanza * fattori[r.tipo_strada]

            self.G.add_edge(m1, m2, weight=peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        if self.G.number_of_edges() == 0:
            return None, None

        pesi = []

        for u, v, data in self.G.edges(data=True):
            pesi.append(data["weight"])

        return min(pesi), max(pesi)

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori = 0
        maggiori = 0

        for u, v, data in self.G.edges(data=True):
            peso = data["weight"]

            if peso < soglia:
                minori += 1

            elif peso > soglia:
                maggiori += 1

        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    def get_cammino_minimo_nx(self, soglia):

        grafo_filtrato = nx.Graph()

        for u, v, data in self.G.edges(data=True):
            if data["weight"] > soglia:
                grafo_filtrato.add_edge(
                    u, v, weight=data["weight"]
                )

        cammino_ottimo = []
        peso_ottimo = float("inf")

        for u, v in combinations(grafo_filtrato.nodes, 2):

            for cammino in nx.all_simple_paths(
                    grafo_filtrato, u, v, cutoff=2):

                if len(cammino) == 3:

                    peso = nx.path_weight(
                        grafo_filtrato, cammino, "weight"
                    )

                    if peso < peso_ottimo:
                        peso_ottimo = peso
                        cammino_ottimo = cammino

        return cammino_ottimo

    def get_cammino_minimo_ricorsivo(self, soglia):

        self._cammino_ottimo = []
        self._peso_ottimo = float("inf")

        for nodo in self.G.nodes:
            self._ricorsione([nodo], 0, soglia)

        return self._cammino_ottimo

    def _ricorsione(self, parziale, peso_parziale, soglia):

        # Caso terminale
        if len(parziale) == 3:

            if peso_parziale < self._peso_ottimo:
                self._peso_ottimo = peso_parziale
                self._cammino_ottimo = parziale.copy()

            return

        # Passo ricorsivo
        ultimo = parziale[-1]

        for vicino in self.G.neighbors(ultimo):

            peso_arco = self.G[ultimo][vicino]["weight"]

            if vicino not in parziale and peso_arco > soglia:

                parziale.append(vicino)

                self._ricorsione(
                    parziale,
                    peso_parziale + peso_arco,
                    soglia
                )

                parziale.pop()