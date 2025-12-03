def formatar_moeda(valor):
    try:
        return f"R$ {valor:,.2f}"
    except Exception:
        return str(valor)
