import flet as ft

from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        # other attributes
        self._mese = 0

    def handle_umidita_media(self, e):
        self._view.lst_result.controls.clear()
        statistiche = self._model.get_media_umidita(self._mese)

        self._view.lst_result.controls.append(
            ft.TextField("l'umidità media nel mese selezionato è: ")
        )
        self._view.lst_result.controls.append(
            ft.TextField(f"Genova: {statistiche[0]:.3f}")
        )
        self._view.lst_result.controls.append(
            ft.TextField(f"Milano: {statistiche[1]:.3f}")
        )
        self._view.lst_result.controls.append(
            ft.TextField(f"Torino: {statistiche[2]:.3f}")
        )
        self._view.update_page()



    def handle_sequenza(self, e):
        pass

    def read_mese(self, e):
        self._mese = int(e.control.value)

