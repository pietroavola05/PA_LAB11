import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_rifugi = []

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) dei rifugi considerando solo le connessioni
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una connessione, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le connessioni da includere.
        """
        print(year)
        self._lista_rifugi = DAO.get_rifugi_anno(year)
        self._dict_rifugi = {}
        for rifugio in self._lista_rifugi:
            self._dict_rifugi[rifugio.id] = rifugio

        self.G.clear()
        self.G.add_nodes_from(self._lista_rifugi)

        self.connessioni = DAO.get_connessioni(year, self._dict_rifugi)

        for connessione in self.connessioni:
            self.G.add_edge(connessione.r1, connessione.r2)


    def get_nodes(self):
        """
        Restituisce la lista dei rifugi presenti nel grafo.
        :return: lista dei rifugi presenti nel grafo.
        """
        return list(self.G.nodes())
        # TODO

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo rifugio.
        :param node: un rifugio (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di rifugi raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        self._visitati = set()
        vicini = []
        vicini = list(self.G.neighbors(start))

        self._ricorsione(start, vicini)

        if start in self._visitati:
            self._visitati.remove(start)

        return list(self._visitati)

    """
        # Usa networkx.dfs_tree per ottenere i nodi raggiungibili (esclude il nodo iniziale).
        # Va in profondità lungo un ramo finché possibile, poi torna indietro (backtracking) (Stack).
        tree = nx.dfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes
    """

    """def get_reachable_bfs(self, start):
        #Usa networkx.bfs_tree per ottenere i nodi raggiungibili (esclude il nodo iniziale)
        # Va per livelli: prima tutti i nodi vicini, poi quelli a distanza maggiore (Queue)
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes"""



    def _ricorsione(self, start, vicini):

        if len((vicini)) == 0:
            return

        for nodo in vicini:
            if nodo not in self._visitati:
                self._visitati.add(nodo)
                nuovi_vicini = list(self.G.neighbors(nodo))
                self._ricorsione(nodo, nuovi_vicini)
            else:
                return

