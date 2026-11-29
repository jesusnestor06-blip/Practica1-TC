"""Interfaz gráfica en Flet para operaciones básicas sobre cadenas y lenguajes."""

import os
from datetime import datetime
import flet as ft
from lenguajes import (
    cerradura_kleene,
    cerradura_positiva,
    prefijos,
    subcadenas,
    sufijos,
)


def formatear_lista_cadenas(lista: list[str]) -> str:
    """Formatea una lista de cadenas mostrando 'λ' para la cadena vacía."""
    elementos = ["λ" if c == "" else c for c in lista]
    return "{ " + ", ".join(elementos) + " }"


def main(page: ft.Page):
    page.title = "Práctica 1 - Operaciones Básicas sobre Lenguajes"
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 24
    page.theme_mode = ft.ThemeMode.LIGHT

    os.makedirs("salidas", exist_ok=True)

    # --- SECCIÓN 1: Prefijos, Sufijos y Subcadenas ---
    txt_cadena = ft.TextField(
        label="Cadena de entrada (w)",
        hint_text="Ejemplo: aba (dejar vacío para cadena λ)",
        width=450,
    )
    res_prefijos = ft.Text(selectable=True)
    res_sufijos = ft.Text(selectable=True)
    res_subcadenas = ft.Text(selectable=True)
    msg_op1 = ft.Text(color=ft.Colors.GREEN_700, weight=ft.FontWeight.BOLD)

    datos_op1: dict[str, str] = {}

    def calcular_op1(e):
        w = txt_cadena.value or ""
        lista_pref = prefijos(w)
        lista_suf = sufijos(w)
        lista_sub = subcadenas(w)

        txt_p = formatear_lista_cadenas(lista_pref)
        txt_s = formatear_lista_cadenas(lista_suf)
        txt_sub = formatear_lista_cadenas(lista_sub)

        res_prefijos.value = f"Prefijos ({len(lista_pref)}): {txt_p}"
        res_sufijos.value = f"Sufijos ({len(lista_suf)}): {txt_s}"
        res_subcadenas.value = f"Subcadenas ({len(lista_sub)}): {txt_sub}"
        msg_op1.value = ""

        datos_op1["contenido"] = (
            f"Cadena analizada: {'λ' if w == '' else w} (longitud {len(w)})\n"
            f"{res_prefijos.value}\n"
            f"{res_sufijos.value}\n"
            f"{res_subcadenas.value}\n"
        )
        page.update()

    def exportar_op1(e):
        if not datos_op1.get("contenido"):
            msg_op1.value = "Primero calcula los resultados antes de exportar."
            msg_op1.color = ft.Colors.RED_700
            page.update()
            return
        nombre = f"salidas/operacion1_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(nombre, "w", encoding="utf-8") as archivo:
            archivo.write(datos_op1["contenido"])
        msg_op1.value = f"Resultados exportados correctamente en: {nombre}"
        msg_op1.color = ft.Colors.GREEN_700
        page.update()

    # --- SECCIÓN 2: Cerradura de Kleene y Cerradura Positiva ---
    txt_alfabeto = ft.TextField(
        label="Alfabeto Σ (símbolos separados por comas)",
        hint_text="Ejemplo: a, b",
        width=320,
    )
    txt_longitud = ft.TextField(
        label="Longitud máxima (k)",
        hint_text="Ejemplo: 3",
        width=180,
        keyboard_type=ft.KeyboardType.NUMBER,
    )
    res_kleene = ft.Text(selectable=True)
    res_positiva = ft.Text(selectable=True)
    msg_op2 = ft.Text(weight=ft.FontWeight.BOLD)

    datos_op2: dict[str, str] = {}

    def calcular_op2(e):
        res_kleene.value = ""
        res_positiva.value = ""
        msg_op2.value = ""
        datos_op2.clear()

        try:
            simbolos = [s.strip() for s in (txt_alfabeto.value or "").split(",")]
            if not (txt_longitud.value or "").strip().isdigit():
                raise ValueError("La longitud máxima (k) debe ser un entero mayor o igual a 0.")
            k = int(txt_longitud.value.strip())

            lista_k = cerradura_kleene(simbolos, k)
            lista_p = cerradura_positiva(simbolos, k)

            txt_k = formatear_lista_cadenas(lista_k)
            txt_p = formatear_lista_cadenas(lista_p)

            res_kleene.value = f"Cerradura de Kleene Σ* ({len(lista_k)} cadenas): {txt_k}"
            res_positiva.value = f"Cerradura Positiva Σ+ ({len(lista_p)} cadenas): {txt_p}"

            datos_op2["contenido"] = (
                f"Alfabeto: {{{', '.join(s for s in simbolos if s)}}} | Longitud máxima k={k}\n"
                f"{res_kleene.value}\n\n"
                f"{res_positiva.value}\n"
            )
        except ValueError as err:
            msg_op2.value = f"Error: {err}"
            msg_op2.color = ft.Colors.RED_700

        page.update()

    def exportar_op2(e):
        if not datos_op2.get("contenido"):
            msg_op2.value = "Primero calcula una cerradura válida antes de exportar."
            msg_op2.color = ft.Colors.RED_700
            page.update()
            return
        nombre = f"salidas/operacion2_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(nombre, "w", encoding="utf-8") as archivo:
            archivo.write(datos_op2["contenido"])
        msg_op2.value = f"Cerraduras exportadas correctamente en: {nombre}"
        msg_op2.color = ft.Colors.GREEN_700
        page.update()

    page.add(
        ft.Text("Operaciones Básicas sobre Cadenas y Lenguajes", size=24, weight=ft.FontWeight.BOLD),
        ft.Divider(),
        ft.Text("1. Subcadenas, Prefijos y Sufijos", size=18, weight=ft.FontWeight.W_600),
        ft.Row([txt_cadena, ft.ElevatedButton("Calcular", on_click=calcular_op1), ft.OutlinedButton("Exportar .txt", on_click=exportar_op1)]),
        res_prefijos,
        res_sufijos,
        res_subcadenas,
        msg_op1,
        ft.Divider(),
        ft.Text("2. Cerradura de Kleene (Σ*) y Cerradura Positiva (Σ+)", size=18, weight=ft.FontWeight.W_600),
        ft.Row([txt_alfabeto, txt_longitud, ft.ElevatedButton("Generar Cerraduras", on_click=calcular_op2), ft.OutlinedButton("Exportar .txt", on_click=exportar_op2)]),
        res_kleene,
        res_positiva,
        msg_op2,
    )


if __name__ == "__main__":
    puerto = int(os.environ.get("FLET_SERVER_PORT", 8550))
    if os.environ.get("FLET_FORCE_WEB_SERVER", "").lower() == "true":
        ft.run(main, view=ft.AppView.WEB_BROWSER, port=puerto)
    else:
        ft.run(main)