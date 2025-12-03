import flet as ft
from app.views.header_layout import HeaderLayout
from app.views.footer_layout import FooterLayout
from app.views.telas.tela_dashboard import TelaDashboard

class LayoutPrincipal:
    def __init__(self, page: ft.Page):
        self.page = page

        # Áreas principais
        self.footer = FooterLayout()
        self.header = HeaderLayout(callback=self.atualizar_footer)

        # Tela inicial (dashboard) recebe referência do footer para atualizações
        self.tela_dashboard = TelaDashboard(self.footer)

    def atualizar_footer(self, texto):
        self.footer.set_text(texto)

    def build(self):
        # limpa e monta a interface principal
        #self.page.views.clear()
        self.page.add(
            ft.Column(
                controls=[
                    self.header.build(),
                    ft.Divider(),
                    self.tela_dashboard.build(),
                    ft.Divider(),
                    self.footer.build()
                ],
                expand=True
            )
        )
