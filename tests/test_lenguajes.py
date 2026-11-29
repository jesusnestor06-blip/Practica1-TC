"""Pruebas unitarias para el módulo de operaciones sobre cadenas y lenguajes."""

import pytest
from lenguajes import (
    MAX_CADENAS,
    cerradura_kleene,
    cerradura_positiva,
    prefijos,
    subcadenas,
    sufijos,
)


def test_cadena_vacia():
    """Verifica prefijos, sufijos y subcadenas para la cadena vacía ('')."""
    assert prefijos("") == [""]
    assert sufijos("") == [""]
    assert subcadenas("") == [""]


def test_cadena_longitud_uno():
    """Verifica prefijos, sufijos y subcadenas para una cadena de longitud 1."""
    assert prefijos("a") == ["", "a"]
    assert sufijos("a") == ["a", ""]
    assert subcadenas("a") == ["", "a"]


def test_cadena_general():
    """Verifica prefijos, sufijos y subcadenas únicas para una cadena de longitud > 1."""
    assert prefijos("abc") == ["", "a", "ab", "abc"]
    assert sufijos("abc") == ["abc", "bc", "c", ""]
    assert subcadenas("aba") == ["", "a", "ab", "aba", "b", "ba"]


def test_alfabeto_un_solo_simbolo():
    """Verifica Sigma* y Sigma+ para un alfabeto de un solo símbolo."""
    assert cerradura_kleene(["a"], 3) == ["", "a", "aa", "aaa"]
    assert cerradura_positiva(["a"], 3) == ["a", "aa", "aaa"]


def test_diferencia_kleene_positiva_longitud_cero():
    """Verifica la diferencia entre Sigma* ({lambda}) y Sigma+ (vacio) con k = 0."""
    alfabeto = ["0", "1"]
    assert cerradura_kleene(alfabeto, 0) == [""]
    assert cerradura_positiva(alfabeto, 0) == []


def test_cerraduras_alfabeto_binario():
    """Verifica Sigma* y Sigma+ para alfabeto binario hasta longitud 2."""
    alfabeto = ["0", "1"]
    assert cerradura_kleene(alfabeto, 2) == ["", "0", "1", "00", "01", "10", "11"]
    assert cerradura_positiva(alfabeto, 2) == ["0", "1", "00", "01", "10", "11"]


def test_limite_doscientas_mil_cadenas():
    """Verifica que se rechace cualquier combinación que supere 200,000 cadenas."""
    # Con |Sigma| = 10 y k = 6 -> 1 + 10 + 100 + 1000 + 10000 + 100000 + 1000000 = 1,111,111 > 200,000
    alfabeto = [str(i) for i in range(10)]
    with pytest.raises(ValueError, match=str(f"{MAX_CADENAS:,}")):
        cerradura_kleene(alfabeto, 6)

    with pytest.raises(ValueError, match=str(f"{MAX_CADENAS:,}")):
        cerradura_positiva(alfabeto, 6)


def test_validaciones_entrada():
    """Verifica que rechace alfabetos vacíos o longitudes negativas."""
    with pytest.raises(ValueError):
        cerradura_kleene([], 2)
    with pytest.raises(ValueError):
        cerradura_kleene(["a", "b"], -1) 