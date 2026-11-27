#!/usr/bin/env python3
"""ASSESS (SEMMA): valida la salida de MapReduce contra un calculo independiente
con pandas sobre el CSV original y genera graficos para el informe."""
import subprocess, io, sys
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = sys.argv[1] if len(sys.argv) > 1 else "."
cols = ["region", "categoria", "num_ventas", "monto_total", "ticket_promedio"]
raw = subprocess.run(["hdfs", "dfs", "-cat", "/user/lab15/salida_ventas/part-*"],
                     capture_output=True, text=True, check=True).stdout
mr = pd.read_csv(io.StringIO(raw), sep="\t", names=cols)

# Calculo independiente (referencia)
df = pd.read_csv(f"{BASE}/datasets/ventas_2025.csv", keep_default_na=False)
df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
ok = df[(df.cantidad > 0) & (df.precio_unit > 0) & (df.region != "N/A")].copy()
ok["monto"] = ok.cantidad * ok.precio_unit
ref = ok.groupby(["region", "categoria"]).agg(num_ref=("monto", "size"), monto_ref=("monto", "sum")).reset_index()

cmp = mr.merge(ref, on=["region", "categoria"])
cmp["dif"] = (cmp.monto_total - cmp.monto_ref).abs()
print(f"Registros originales : {len(df):,}")
print(f"Registros validos    : {len(ok):,}  (descartados {len(df) - len(ok):,} = {(len(df)-len(ok))/len(df):.2%})")
print(f"Grupos MapReduce     : {len(mr)}  | grupos referencia: {len(ref)}")
print(f"Validos MapReduce    : {mr.num_ventas.sum():,}")
print(f"Conteos identicos    : {(cmp.num_ventas == cmp.num_ref).all()}")
print(f"Diferencia max monto : {cmp.dif.max():.4f} (redondeo)")
print()
reg = mr.groupby("region").monto_total.sum().sort_values(ascending=False)
tot = reg.sum()
print("Ventas totales por region (S/):")
for r, v in reg.items():
    print(f"  {r:<10} {v:>18,.2f}  {v/tot:6.1%}")
print()
print("Top 5 combinaciones region-categoria:")
print(mr.sort_values("monto_total", ascending=False).head(5).to_string(index=False))

# Graficos
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(7, 3.6))
(reg / 1e6).plot.barh(ax=ax, color="#595959"); ax.invert_yaxis()
ax.set_xlabel("Millones de S/"); ax.set_ylabel(""); ax.set_title("Ventas 2025 por región (salida MapReduce)")
for i, v in enumerate(reg / 1e6): ax.text(v, i, f" {v:,.0f}", va="center", fontsize=9)
fig.tight_layout(); fig.savefig(f"{BASE}/capturas/graf_region.png", dpi=160)

piv = mr.pivot(index="region", columns="categoria", values="monto_total").loc[reg.index] / 1e6
fig, ax = plt.subplots(figsize=(7, 3.8))
piv.plot.bar(stacked=True, ax=ax, colormap="Greys", width=0.7, edgecolor="black", linewidth=0.4)
ax.set_ylabel("Millones de S/"); ax.set_xlabel(""); ax.set_title("Composición por categoría")
ax.legend(fontsize=8, frameon=False, ncol=5, loc="upper right"); plt.xticks(rotation=0)
fig.tight_layout(); fig.savefig(f"{BASE}/capturas/graf_categoria.png", dpi=160)
