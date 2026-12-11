"""Reparte lotes de OCR sin repetir los ya lanzados.

Uso: python temp/trabajo/voetius-siguiente.py <carpeta> <n> [--reiniciar]
Imprime los n lotes siguientes cuyas páginas aún no tienen texto y que no
están en <carpeta>/lanzados.txt, y los anota ahí. --reiniciar vacía la lista
(para volver a repartir lo que quedó pendiente tras una tanda).
"""
import json, os, sys

carpeta, n = sys.argv[1], int(sys.argv[2])
lanz = os.path.join(carpeta, "lanzados.txt")
if "--reiniciar" in sys.argv and os.path.exists(lanz):
    os.remove(lanz)
hechos = set(open(lanz, encoding="utf-8").read().split()) if os.path.exists(lanz) else set()
m = json.load(open(os.path.join(carpeta, "manifiesto.json"), encoding="utf-8"))
# duplicadas.txt: rangos de páginas repetidas en el escaneo (no se transcriben)
excluir = set()
dup = os.path.join(carpeta, "duplicadas.txt")
if os.path.exists(dup):
    for r in open(dup, encoding="utf-8").read().split():
        a, _, b = r.partition("-")
        excluir.update(range(int(a), int(b or a) + 1))
salida = []
for lote in m["lotes"]:
    if lote["id"] in hechos:
        continue
    faltan = [p for p in lote["paginas"]
              if p not in excluir
              and not os.path.exists(os.path.join(carpeta, "texto", "p%04d.txt" % p))]
    if not faltan:
        continue
    # si «preparar» aún no hizo la imagen, el lote espera (permite empezar antes de que termine)
    if not all(os.path.exists(os.path.join(carpeta, "paginas", "p%04d.png" % p)) for p in faltan):
        continue
    salida.append((lote["id"], faltan))
    if len(salida) >= n:
        break
with open(lanz, "a", encoding="utf-8") as f:
    for i, _ in salida:
        f.write(i + "\n")
for i, faltan in salida:
    print(i, " ".join("p%04d" % p for p in faltan))
