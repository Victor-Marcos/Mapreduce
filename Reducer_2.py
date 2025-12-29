#!/usr/bin/env python3
import sys

stats = {}

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue

    partes = linea.split(';')
    equipo = partes[0]
    
    # Recibimos las sumas y counts del Combiner: [gL, cL, gV, cV]
    try:
        valores = list(map(float, partes[1:]))
    except ValueError:
        continue

    if equipo not in stats:
        stats[equipo] = [0.0, 0.0, 0.0, 0.0]
    
    # Acumulamos los totales globales
    for i in range(4):
        stats[equipo][i] += valores[i]

# FASE FINAL: Salida en formato vertical (dos líneas por equipo)
for eq in sorted(stats.keys()):
    gL, pL, gV, pV = stats[eq]
    
    mL = gL / pL if pL > 0 else 0.0
    mV = gV / pV if pV > 0 else 0.0
    
    # Imprimimos según el formato requerido
    print(f"{eq};Local;{mL:.2f}")
    print(f"{eq};Visitante;{mV:.2f}")