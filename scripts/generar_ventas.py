#!/usr/bin/env python3
"""Genera un dataset sintetico de ventas (CSV) para el laboratorio.
Incluye ~1% de registros sucios para practicar la fase MODIFY de SEMMA."""
import csv, random, sys
from datetime import date, timedelta

random.seed(15)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
regiones = ["Lima", "Arequipa", "Trujillo", "Cusco", "Piura", "Chiclayo"]
peso_reg = [40, 15, 12, 10, 12, 11]
categorias = {"Electronica": (80, 2500), "Ropa": (20, 300), "Alimentos": (5, 120),
              "Hogar": (30, 900), "Deportes": (25, 600)}
canales = ["Tienda", "Online", "Mayorista"]
inicio = date(2025, 1, 1)

w = csv.writer(sys.stdout)
w.writerow(["id_venta", "fecha", "region", "categoria", "canal", "cantidad", "precio_unit", "id_cliente"])
for i in range(1, N + 1):
    cat = random.choice(list(categorias))
    lo, hi = categorias[cat]
    fila = [i, (inicio + timedelta(days=random.randint(0, 364))).isoformat(),
            random.choices(regiones, peso_reg)[0], cat, random.choices(canales, [50, 35, 15])[0],
            random.randint(1, 10), round(random.uniform(lo, hi), 2), f"C{random.randint(1, 50000):05d}"]
    r = random.random()
    if r < 0.004: fila[5] = ""            # cantidad faltante
    elif r < 0.007: fila[6] = "-1"        # precio invalido
    elif r < 0.010: fila[2] = "N/A"       # region desconocida
    w.writerow(fila)
