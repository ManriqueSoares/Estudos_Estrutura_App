import flet as ft
from app.views.layout_principal import LayoutPrincipal

def main(page: ft.Page):
    page.title = "Sistema Completo - Flet"
    page.window_width = 900
    page.window_height = 600
    page.theme_mode = "light"
    layout = LayoutPrincipal(page)
    layout.build()

ft.app(target=main)

