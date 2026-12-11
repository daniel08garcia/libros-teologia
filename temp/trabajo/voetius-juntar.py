# Une en sermones/sNN.es.txt los párrafos que voetius-preparar.py partió en un mal lugar (detrás de una abreviatura
# como «Mat.», «cap.», «an.», o delante de una minúscula o un número), para que el HTML no tenga párrafos que empiezan
# a media frase. Solo toca los cortes que hizo el script (el párrafo latino no existe entero en el .txt original).
# También quita el párrafo suelto «De quæstione hac» (resto del título de la disp. III al final de la II).
# Correr después de "sermones.js unir" y antes de "html". Uso: python temp/trabajo/voetius-juntar.py [--aplicar] [--pars2]
import io, json, re, sys

W = "temp/trabajo/voetius"
ORIG = "temp/originales/[GV] Selectae Disputationes Theologicae (Pars I).txt"
if "--pars2" in __import__("sys").argv:  # Pars II
    W, ORIG = "temp/trabajo/voetius2", "temp/originales/[GV] Selectae Disputationes Theologicae (Pars II).txt"
APLICAR = "--aplicar" in sys.argv


def parrafos(t):
    return [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip()]


orig = set(parrafos(io.open(ORIG, encoding="utf-8").read()))
m = json.load(io.open(f"{W}/manifiesto.json", encoding="utf-8"))
total = 0
for s in m["sermones"]:
    la = []
    for f in s["fragmentos"]:
        la += parrafos(io.open(f"{W}/fragmentos/{f['clave']}.en.txt", encoding="utf-8").read())
    ruta = f"{W}/sermones/{s['clave']}.es.txt"
    es = parrafos(io.open(ruta, encoding="utf-8").read())
    if len(es) != len(la):
        print(f"OJO {s['clave']}: {len(es)} párrafos en español y {len(la)} en latín; no se toca")
        continue
    nuevo_la, nuevo_es, n = [], [], 0
    for a, b in zip(la, es):
        if a.strip() == "De quæstione hac":
            n += 1
            continue
        if nuevo_la:
            prev = nuevo_la[-1]
            artificial = prev not in orig and not prev.startswith("#")
            malo = (not re.search(r"[.?!]$", prev) or re.match(r"[a-zæœ\d(\[]", a)
                    or re.search(r"(^|\s)[A-ZÆa-zæ]{1,7}\.$", prev) and re.match(r"\d", a))
            if artificial and malo and not a.startswith("#") and not re.match(r"\[\d+\] ", a):
                nuevo_la[-1] = prev + " " + a
                nuevo_es[-1] = nuevo_es[-1] + " " + b
                n += 1
                continue
        nuevo_la.append(a)
        nuevo_es.append(b)
    if n:
        total += n
        print(f"{s['clave']}: {n} uniones ({len(es)} -> {len(nuevo_es)} párrafos)")
        if APLICAR:
            io.open(ruta, "w", encoding="utf-8", newline="\n").write("\n\n".join(nuevo_es) + "\n")
print("total:", total, "" if APLICAR else "(sin --aplicar no se escribió nada)")
