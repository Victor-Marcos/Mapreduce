#!/usr/bin/env python3
import sys

def mapper():
    for linea in sys.stdin:
        linea = linea.strip()
        # Saltamos la línea de encabezado
        if not linea or linea.startswith(',Season') or linea.startswith('Season'):
            continue

        datos = linea.split(',')
        
        # Según tu 'head', las columnas son:
        # [0] ID, [1] Season, [2] Game, [3] Score, [4] Teams, [5] Home, [6] Away
        if len(datos) < 7:
            continue

        marcador = datos[3].strip()
        equipo_local = datos[5].strip()
        equipo_visitante = datos[6].strip()

        try:
            # Separamos goles: "1-2" -> 1 y 2
            goles_l, goles_v = map(int, marcador.split('-'))

            if goles_l > goles_v:
                print(f"{equipo_local};3")
                print(f"{equipo_visitante};0")
            elif goles_l < goles_v:
                print(f"{equipo_local};0")
                print(f"{equipo_visitante};3")
            else:
                print(f"{equipo_local};1")
                print(f"{equipo_visitante};1")
        except ValueError:
            continue

if __name__ == "__main__":
    mapper()