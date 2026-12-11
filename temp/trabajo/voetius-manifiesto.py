# Copia plan.json (de voetius-preparar.py) al manifiesto.json que crea "sermones.js dividir".
# Uso: python temp/trabajo/voetius-manifiesto.py [--pars2]
import io, json
import sys
P2 = "--pars2" in sys.argv  # Pars II: temp/trabajo/voetius2, 1655
W = "temp/trabajo/voetius2" if P2 else "temp/trabajo/voetius"
FECHA = "1655-01-01" if P2 else "1648-01-01"
plan = json.load(io.open(f"{W}/plan.json", encoding="utf-8"))
m = json.load(io.open(f"{W}/manifiesto.json", encoding="utf-8"))
assert len(plan) == len(m["sermones"]), (len(plan), len(m["sermones"]))
m["comun"]["autor"] = "Gisbertus Voetius"
m["comun"]["fecha"] = FECHA
for p, s in zip(plan, m["sermones"]):
    assert s["encabezado_en"][:40] == p["inicio"][:40], (s["clave"], s["encabezado_en"][:40], p["inicio"][:40])
    s["autor"] = "Gisbertus Voetius"
    s["destino"], s["fecha"], s["id"] = p["destino"], p["fecha"], p["id"]
    s["saltar_parrafos"] = p["saltar"]
    s["versiculo"] = p["versiculo"]
    s["titulo"] = p["titulo"]
    s["titulo_original"] = p["titulo_original"]
    s["archivo"] = p["destino"] + "/" + p["titulo"] + ".html"
io.open(f"{W}/manifiesto.json", "w", encoding="utf-8", newline="\n").write(json.dumps(m, ensure_ascii=False, indent=1) + "\n")
print("manifiesto actualizado:", len(plan), "piezas,", sum(len(s["fragmentos"]) for s in m["sermones"]), "fragmentos")
