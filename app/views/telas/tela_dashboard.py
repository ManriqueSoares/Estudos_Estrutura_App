import flet as ft
from app.components.widgets import BotaoPrimario, InputPadrao
from app.services.calculadora_service import CalculadoraService
from app.utils.formatacao import formatar_moeda

class TelaDashboard:
    def __init__(self, footer):
        self.footer = footer
        self.input_a = InputPadrao("12")
        self.input_b = InputPadrao("30")

    def calcular(self, e):
        try:
            a = float(self.input_a.value)
            b = float(self.input_b.value)
        except Exception as exc:
            self.footer.set_text(f"Entrada inválida: {exc}")
            return
        resultado = CalculadoraService.somar(a, b)
        self.footer.set_text(f"Resultado: {formatar_moeda(resultado)}")

    def build(self):
        return ft.Container(
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Text("Dashboard", size=22, weight=ft.FontWeight.BOLD),
                    ft.Row(controls=[
                        ft.Column(controls=[
                            ft.Text("Valor A"),
                            self.input_a
                        ]),
                        ft.Column(controls=[
                            ft.Text("Valor B"),
                            self.input_b
                        ]),
                        ft.Column(controls=[
                            ft.Text("Ações"),
                            BotaoPrimario("Calcular A + B", self.calcular)
                        ])
                    ], spacing=30)
                ]
            )
        )
