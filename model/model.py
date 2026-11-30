from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        #notabene: prima di costruire il grafo, lo pulisco, altrimenti
        #restano dentro fli archi della ricerca precedente!!
        self.G.clear()
        #carico tutte le filiali e costruisco la id_map
        self._nodes=DAO.get_all_filiali()
        if self._nodes is None:
            return

        self._id_map = {}
        for filiale in self._nodes:
            self._id_map[filiale.id] = filiale

        #inserisco le filiali come nodi del grafo:
        self.G.add_nodes_from(self._nodes)

        #carico i collegamenti aggregati dal DB e aggiungo gli archi validi
        self._edges = DAO.get_collegamenti()
        if self._edges is None:
            return

        for c in self._edges:
            importo_medio = c["somma_importi"] / c["num_bonifici"]
            if importo_medio >= threshold:
                f1 = self._id_map[c["f1"]]
                f2 = self._id_map[c["f2"]]
                self.G.add_edge(f1, f2, weight=importo_medio)


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return list(self.G.edges(data=True))