#!/usr/bin/env python3
import sys

stats = {}

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue

    partes = linea.split(';')
    equipo = partes[0]
    # golesL, countL, golesV, countV
    valores = list(map(int, partes[1:]))

    if equipo not in stats:
        stats[equipo] = [0, 0, 0, 0]
    
    # Sumamos todo localmente en este nodo
    for i in range(4):
        stats[equipo][i] += valores[i]

# El Combiner emite la SUMA y el COUNT acumulados de este nodo
for equipo, valores in stats.items():
    v = list(map(str, valores))
    print(f"{equipo};{';'.join(v)}")