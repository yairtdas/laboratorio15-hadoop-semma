#!/usr/bin/env python3
"""MAPPER (Hadoop Streaming) - fases MODIFY + MODEL de SEMMA.
Limpia cada registro y emite: region|categoria \t monto \t 1
Los registros invalidos se cuentan con un contador de Hadoop."""
import sys

for linea in sys.stdin:
    campos = linea.strip().split(",")
    if len(campos) != 8 or campos[0] == "id_venta":
        continue
    _, fecha, region, categoria, canal, cantidad, precio, _ = campos
    try:
        cantidad = int(cantidad); precio = float(precio)
        if cantidad <= 0 or precio <= 0 or region == "N/A":
            raise ValueError
    except ValueError:
        sys.stderr.write("reporter:counter:SEMMA,RegistrosDescartados,1\n")
        continue
    sys.stderr.write("reporter:counter:SEMMA,RegistrosValidos,1\n")
    print(f"{region}|{categoria}\t{cantidad * precio:.2f}\t1")
