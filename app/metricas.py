def taxa_de_sucesso(passaram, total):
    if total == 0:
        raise ValueError("Total não pode ser zero")
    taxa_resultado = passaram / total * 100
    return taxa_resultado

