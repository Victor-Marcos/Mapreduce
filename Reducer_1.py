#!/usr/bin/env python3
import sys

def reducer():
    puntos_acumulados = {}

    for linea in sys.stdin:
        linea = linea.strip()
        if not linea:
            continue

        try:
            # Recibe el formato "Equipo;Puntos" del mapper
            equipo, puntos = linea.split(';')
            puntos = int(puntos)

            # Sumar puntos al diccionario
            puntos_acumulados[equipo] = puntos_acumulados.get(equipo, 0) + puntos
        except ValueError:
            continue

    # Emitir resultados finales ordenados alfabéticamente (según pide el PDF)
    for equipo in sorted(puntos_acumulados.keys()):
        print(f"{equipo};{puntos_acumulados[equipo]}")

if __name__ == "__main__":
    reducer()