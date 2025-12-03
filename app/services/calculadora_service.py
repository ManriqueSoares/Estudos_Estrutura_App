class CalculadoraService:

    @staticmethod
    def somar(a, b):
        return a + b

    @staticmethod
    def calcular_juros_compostos(capital, taxa_mensal, meses):
        # fórmula simples de juros compostos: C * (1 + i) ** n
        return capital * ((1 + taxa_mensal) ** meses)
