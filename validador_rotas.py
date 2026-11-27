def validar_cep(cep: str) -> bool:
    return len(cep) == 8 and cep.isdigit()
