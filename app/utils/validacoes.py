def validar_numero(valor):
    try:
        float(valor)
        return True
    except Exception:
        return False
