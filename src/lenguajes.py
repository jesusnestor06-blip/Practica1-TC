"""Módulo de funciones puras para operaciones básicas sobre cadenas y lenguajes."""

from itertools import product

MAX_CADENAS = 200_000


def prefijos(cadena: str) -> list[str]:
    """Retorna todos los prefijos de una cadena, incluyendo la cadena vacía ('')."""
    return [cadena[:i] for i in range(len(cadena) + 1)]


def sufijos(cadena: str) -> list[str]:
    """Retorna todos los sufijos de una cadena, incluyendo la cadena vacía ('')."""
    return [cadena[i:] for i in range(len(cadena) + 1)]


def subcadenas(cadena: str) -> list[str]:
    """Retorna todas las subcadenas únicas de una cadena, incluyendo la cadena vacía ('')."""
    resultado = [""]
    vistos = {""}
    n = len(cadena)
    for i in range(n):
        for j in range(i + 1, n + 1):
            sub = cadena[i:j]
            if sub not in vistos:
                vistos.add(sub)
                resultado.append(sub)
    return resultado


def limpiar_alfabeto(alfabeto: list[str] | set[str] | tuple[str, ...]) -> list[str]:
    """Valida y elimina duplicados preservando el orden del alfabeto."""
    simbolos_unicos: list[str] = []
    for s in alfabeto:
        s_limpio = s.strip()
        if s_limpio and s_limpio not in simbolos_unicos:
            simbolos_unicos.append(s_limpio)
    if not simbolos_unicos:
        raise ValueError("El alfabeto no puede estar vacío.")
    return simbolos_unicos


def contar_cadenas_kleene(tam_alfabeto: int, longitud_max: int) -> int:
    """Calcula el total de cadenas en Sigma* hasta longitud_max."""
    if longitud_max < 0:
        raise ValueError("La longitud máxima debe ser mayor o igual a 0.")
    return sum(tam_alfabeto**i for i in range(longitud_max + 1))


def contar_cadenas_positiva(tam_alfabeto: int, longitud_max: int) -> int:
    """Calcula el total de cadenas en Sigma+ hasta longitud_max."""
    if longitud_max < 0:
        raise ValueError("La longitud máxima debe ser mayor o igual a 0.")
    if longitud_max == 0:
        return 0
    return sum(tam_alfabeto**i for i in range(1, longitud_max + 1))


def cerradura_kleene(
    alfabeto: list[str] | set[str] | tuple[str, ...], longitud_max: int
) -> list[str]:
    """Genera Sigma* hasta longitud_max, rechazando si supera MAX_CADENAS (200,000)."""
    simbolos = limpiar_alfabeto(alfabeto)
    total = contar_cadenas_kleene(len(simbolos), longitud_max)
    if total > MAX_CADENAS:
        raise ValueError(
            f"La operación generaría {total:,} cadenas, superando el límite permitido de {MAX_CADENAS:,}."
        )

    resultado: list[str] = []
    for k in range(longitud_max + 1):
        for tupla in product(simbolos, repeat=k):
            resultado.append("".join(tupla))
    return resultado


def cerradura_positiva(
    alfabeto: list[str] | set[str] | tuple[str, ...], longitud_max: int
) -> list[str]:
    """Genera Sigma+ hasta longitud_max, rechazando si supera MAX_CADENAS (200,000)."""
    simbolos = limpiar_alfabeto(alfabeto)
    total = contar_cadenas_positiva(len(simbolos), longitud_max)
    if total > MAX_CADENAS:
        raise ValueError(
            f"La operación generaría {total:,} cadenas, superando el límite permitido de {MAX_CADENAS:,}."
        )

    if longitud_max == 0:
        return []

    resultado: list[str] = []
    for k in range(1, longitud_max + 1):
        for tupla in product(simbolos, repeat=k):
            resultado.append("".join(tupla))
    return resultado