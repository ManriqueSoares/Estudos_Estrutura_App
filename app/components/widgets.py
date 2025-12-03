import flet as ft

class TituloTexto(ft.Text):
    def __init__(self, value):
        super().__init__(value, size=18, weight=ft.FontWeight.BOLD)

class BotaoPrimario(ft.ElevatedButton):
    def __init__(self, text, on_click):
        super().__init__(text=text, on_click=on_click)

class InputPadrao(ft.TextField):
    def __init__(self, value=""):
        super().__init__(value=value, width=120)
