import pytest
from app.metricas import taxa_de_sucesso


def test_caso_normal():
    passaram = 8
    total = 10

    resultado = taxa_de_sucesso(passaram, total)

    assert resultado == 80.0


def test_caso_todos_passaram():
    passaram = 10
    total = 10

    resultado = taxa_de_sucesso(passaram, total)

    assert resultado == 100.00


def test_caso_todos_nao_passaram():
    passaram = 0
    total = 10

    resultado = taxa_de_sucesso(passaram, total)

    assert resultado == 0.0


def test_caso_total_zero():
    passaram = 0
    total = 0

    with pytest.raises(ValueError):
        taxa_de_sucesso(passaram, total)
    