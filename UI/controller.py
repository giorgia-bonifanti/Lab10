import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        soglia_str= self._view.importo_medio_minimo.value

        #controllo campo vuoto
        if soglia_str is None or soglia_str.strip() == "":
            self._view.show_alert("Inserire un valore numerico per la soglia!")
            return

        #controllo formato numerico
        try:
            threshold = float(soglia_str.replace(",", "."))
        except ValueError:
            self._view.show_alert("Valore non valido: inserire un numero!")
            return

        if threshold < 0:
            self._view.show_alert("La soglia non può essere negativa!")
            return

        #costruisco il grafo con la soglia inserita
        self._model.costruisci_grafo(threshold)

        #pulisco e aggiorno la list view
        self._view.lista_visualizzazione.controls.clear()

        num_nodi = self._model.get_num_nodes()
        num_archi = self._model.get_num_edges()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali (nodi): {num_nodi}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti (archi): {num_archi}")
        )

        edges = self._model.get_all_edges()
        indice = 1
        for u, v, data in edges:
            peso = data["weight"]
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{indice}) {u} <-> {v} | Valore medio: € {peso:.2f}")
            )
            indice = indice + 1

        self._view.update()












