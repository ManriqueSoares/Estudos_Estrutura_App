import flet as ft

class FooterLayout:
    def __init__(self):
        self.status = ft.Text("Pronto.", size=16)

    def set_text(self, texto):
        self.status.value = texto
        self.status.update()

    def build(self):
        return ft.Container(
            padding=15,
            bgcolor="#E5E7EB",
            content=self.status
        )
