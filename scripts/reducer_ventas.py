#!/usr/bin/env python3
"""REDUCER (Hadoop Streaming): agrega por clave region|categoria.
Salida: region \t categoria \t num_ventas \t monto_total \t ticket_promedio"""
import sys

def emitir(clave, total, n):
    region, categoria = clave.split("|")
    print(f"{region}\t{categoria}\t{n}\t{total:.2f}\t{total / n:.2f}")

actual, total, n = None, 0.0, 0
for linea in sys.stdin:
    clave, monto, c = linea.rstrip("\n").split("\t")
    if clave != actual:
        if actual is not None:
            emitir(actual, total, n)
        actual, total, n = clave, 0.0, 0
    total += float(monto); n += int(c)
if actual is not None:
    emitir(actual, total, n)
