import flet as ft
from app.components.widgets import BotaoPrimario, TituloTexto
from app.services.usuario_service import UsuarioService

class HeaderLayout:
    def __init__(self, callback):
        self.callback = callback
        self.usuario_service = UsuarioService()

    def carregar_usuario(self, e):
        # busca usuário (exemplo) e atualiza footer via callback
        nome = self.usuario_service.buscar_nome_usuario(1)
        self.callback(f"Usuário encontrado: {nome}")

    def realizar_calculo_complexo(self, e):
        # exemplo de operação mais complexa
        resultado = self.usuario_service.calculo_complexo_exemplo(1000, 0.075, 24)
        self.callback(f"Resultado cálculo: {resultado:.4f}")

    def build(self):
        return ft.Container(
            padding=15,
            bgcolor="#F3F4F6",
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(controls=[
                        TituloTexto("Header - Controles"),
                        BotaoPrimario("Carregar Usuário", self.carregar_usuario),
                        BotaoPrimario("Calcular (ex.)", self.realizar_calculo_complexo),
                    ]),
                    ft.Text("v1.0", size=12)
                ]
            )
        )
