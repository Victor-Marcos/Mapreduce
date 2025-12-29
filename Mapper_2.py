#!/usr/bin/env python3
import sys

for linea in sys.stdin:
    linea = linea.strip()
    if not linea or linea.startswith(',Season') or linea.startswith('Season'):
        continue

    datos = linea.split(',')
    if len(datos) < 7:
        continue

    marcador = datos[3].strip()
    e_local = datos[5].strip()
    e_visitante = datos[6].strip()

    try:
        goles_l, goles_v = map(int, marcador.split('-'))
        # Emitimos: equipo;goles_Local;numero de partidos local;goles_Visitante; numero de particos visitante
        print(f"{e_local};{goles_l};1;0;0")
        print(f"{e_visitante};0;0;{goles_v};1")
    except ValueError:
        continue