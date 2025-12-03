from app.database.conexao import ConexaoDB
from app.services.calculadora_service import CalculadoraService

class UsuarioService:
    def __init__(self):
        self.db = ConexaoDB()

    def buscar_nome_usuario(self, id_usuario):
        result = self.db.consultar(
            "SELECT nome FROM usuarios WHERE id = ?", (id_usuario,)
        )
        if result:
            return result[0][0]
        return "Usuário não encontrado"

    def calculo_complexo_exemplo(self, capital, taxa_mensal, meses):
        # demonstra integração entre service e cálculo financeiro
        return CalculadoraService.calcular_juros_compostos(capital, taxa_mensal, meses)
