# Prepara un volumen de "The Complete Works of Richard Sibbes" (Nichol/Grosart, 1862–64; transcrito con ocr.py)
# para sermones.js. Copia de owen-preparar.py con dos cambios:
# - Las NOTES de Grosart al final de cada obra (llamadas "(a)", "(f*)" en el texto) pasan a notas al pie
#   numeradas: cada llamada se vuelve "[K]" (K sigue a la última nota del volumen) y la nota va al final de la
#   pieza (o parte) donde está su llamada. Las notas se emparejan con el bloque NOTES que sigue a la llamada;
#   no se tocan los párrafos que empiezan con una letra (enumeraciones, listas de ediciones de la NOTE).
#   Los párrafos que siguen a una nota dentro del bloque (citas largas, diálogos) van detrás de ella.
# - BASE = siglo/XVII/Richard Sibbes.
# La configuración de cada volumen va en temp/trabajo/sibbesN-plan.py:
#   ORIG, SALIDA, OBRAS [(línea ini, línea fin, carpeta, fecha)], y opcionalmente REEMPLAZAR, QUITAR,
#   BORRAR_TITULO, PREFACIO, JUNTAR, SEPARAR, CORTES_TEXTO.
# - carpeta "" publica en la carpeta del autor (siglo/XVII/John Owen).
# - Cada pieza empieza en un título "## ". QUITAR: no se publica. BORRAR_TITULO: el título se quita y su texto
#   va con la pieza anterior. JUNTAR: la pieza se agrega a la anterior. PREFACIO: id 0 (se juntan si van seguidos).
# - Las piezas pequeñas (< 2.500 caracteres, salvo capítulos) se agregan a la anterior.
# - Las piezas de más de 85.000 caracteres se cortan en partes de unos 65.000, entre párrafos y nunca delante de
#   una nota; si se puede, antes de un "### ".
# - Cada nota del bloque "__________" pasa a ser un párrafo propio.
# Uso: python temp/trabajo/sibbes-preparar.py <N>
import importlib.util, io, json, math, os, re, sys

VOL = sys.argv[1]
spec = importlib.util.spec_from_file_location("plan", f"temp/trabajo/sibbes{VOL}-plan.py")
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
ORIG, SALIDA, OBRAS = C.ORIG, C.SALIDA, C.OBRAS
REEMPLAZAR = getattr(C, "REEMPLAZAR", [])
QUITAR = getattr(C, "QUITAR", set())
BORRAR_TITULO = getattr(C, "BORRAR_TITULO", set())
PREFACIO = getattr(C, "PREFACIO", set())
JUNTAR = getattr(C, "JUNTAR", set())
SEPARAR = getattr(C, "SEPARAR", set())
CORTES_TEXTO = getattr(C, "CORTES_TEXTO", {})
ID_INICIAL = getattr(C, "ID_INICIAL", {})  # {carpeta: último id ya publicado}, para obras que siguen de otro volumen
BASE = "siglo/XVII/Richard Sibbes"
PEQUENA, GRANDE, PARTE = 2500, 85000, 65000


def romano(n):
    out = ""
    for v, s in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                 (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s; n -= v
    return out


PEQ = {"a", "an", "the", "of", "in", "on", "to", "and", "but", "or", "for", "by", "his", "at", "with", "into", "as",
       "it", "is", "from", "that"}


def titulo_ingles(t):
    t = re.sub(r"^#+ ", "", t).strip()
    t = re.sub(r"\[\d+\]", "", t).strip().rstrip(".,:")
    if sum(c.isupper() for c in t) > 0.6 * max(1, sum(c.isalpha() for c in t)):
        ps = t.lower().split()
        t = " ".join(p if (i and p in PEQ) else p[:1].upper() + p[1:] for i, p in enumerate(ps))
    return re.sub(r"\b(Chap\.?) ([IVXLivxl]+)\b", lambda m: m.group(1) + " " + m.group(2).upper(), t)


def parrafos(lineas):
    return [p.strip() for p in re.split(r"\n\s*\n", "\n".join(lineas)) if p.strip()]


def notas_aparte(ps):
    out = []
    for p in ps:
        if p.startswith("__________"):
            out.extend(l.strip() for l in p.split("\n")[1:] if l.strip())
        else:
            out.append(p)
    return out


L = io.open(ORIG, encoding="utf-8").read().split("\n")
for n, ini, f in REEMPLAZAR:
    assert L[n - 1].startswith(ini), (n, L[n - 1][:80])
    L[n - 1] = f(L[n - 1])
N = len(L)

# ---- NOTES de Grosart -> notas al pie numeradas (las líneas borradas quedan vacías: los números no cambian)
RE_LETRA = re.compile(r"\(([a-z]{1,4}\*?)\)")
RE_ENTRADA = re.compile(r"^\(([a-z]{1,4}\*?)\)\s*(?:(?:Pp?\.|Page)\s*[\dxivlc]+[^—\n]{0,40}?\s*—\s*)?(.*)$")
K = max([int(x) for x in re.findall(r"^\[(\d+)\] ", "\n".join(L), re.M)] or [0])
# Una sola nota al final de una obra va bajo "### NOTE." y sin letra ("Page 362, line 3d from top, 'As Leo
# saith,' &c."), aunque la llamada del texto es "(a)": se convierte en una sección NOTES de una entrada.
for i in range(N - 2):
    sig = L[i + 2] if not L[i + 1].strip() else L[i + 1]
    if L[i].strip() == "### NOTE." and re.match(r"^(Page|P\.) \d+", sig):
        L[i] = "### NOTES."
        k = i + 2 if not L[i + 1].strip() else i + 1
        L[k] = "(a) " + re.sub(r"^(Page|P\.) \d+, line [^,]+, ", "", L[k])
    elif L[i].strip() == "### NOTE." and re.match(r"^\(a\)\s*(P\.|Page)\s*\d", sig):
        L[i] = "### NOTES."  # nota de Grosart al final de una obra, ya con su letra
NOTAS_LETRA = {}   # K -> [párrafo "[K] …", continuaciones…]
avisos = []
previo = 0         # primera línea (índice) del tramo que remite al bloque siguiente
i = 0
while i < N:
    if not re.match(r"^#{2,3} NOTES\.?(\[\d+\])?$", L[i].strip()):
        i += 1
        continue
    # bloque: hasta el siguiente título
    j = i + 1
    while j < N and not L[j].startswith("## ") and not L[j].startswith("### "):
        j += 1
    entradas, actual = {}, None
    for k in range(i, j):
        l = L[k]
        if l.startswith("__________") or re.match(r"^\[\d+\] ", l):
            continue  # notas al pie de las notas: se quedan
        m = RE_ENTRADA.match(l)
        if m:
            actual = m.group(1)
            if actual in entradas:
                avisos.append(f"L{k + 1}: nota ({actual}) repetida en el bloque NOTES")
            entradas[actual] = [m.group(2).strip()]
        elif l.strip() and k > i:
            if actual is None:
                avisos.append(f"L{k + 1}: párrafo suelto antes de la primera nota: {l[:60]}")
                continue
            entradas[actual].append(l.strip())
        L[k] = ""
    # llamadas en el tramo previo, también dentro de las notas al pie ("[470] Urban VIII (f).—G.")
    asignadas = {}
    for k in range(previo, i):
        l = L[k]
        if l.startswith("#") or not l.strip() or RE_LETRA.match(l):
            continue  # títulos y párrafos que empiezan con letra (listas de ediciones de la NOTE)

        def cambiar(mm):
            global K
            letra = mm.group(1)
            if letra not in entradas:
                return mm.group(0)
            if letra not in asignadas:
                K += 1
                asignadas[letra] = K
                NOTAS_LETRA[K] = ["[%d] %s" % (K, entradas[letra][0])] + entradas[letra][1:]
            else:  # una letra repetida suele ser una errata del impreso: compara la página de la nota
                avisos.append(f"L{k + 1}: llamada ({letra}) repetida: ...{l[max(0, mm.start() - 50):mm.start()]}")
            return "[%d]" % asignadas[letra]
        L[k] = RE_LETRA.sub(cambiar, l)
    for letra in entradas:
        if letra not in asignadas:
            avisos.append(f"L{i + 1}: nota ({letra}) sin llamada en el texto: {entradas[letra][0][:60]}")
    previo = j
    i = j
for a in avisos:
    print("AVISO", a)
print(len(NOTAS_LETRA), "notas de Grosart pasadas a notas al pie")

titulos2 = [i + 1 for i, l in enumerate(L) if l.startswith("## ")]

piezas = []
for o0, o1, carpeta, fecha in OBRAS:
    o1 = min(o1, N)
    inicios = [x for x in titulos2 if o0 <= x <= o1]
    if not inicios or inicios[0] != o0:
        inicios = [o0] + inicios
    for k, a in enumerate(inicios):
        b = inicios[k + 1] - 1 if k + 1 < len(inicios) else o1
        if a in QUITAR:
            continue
        lineas = L[a - 1:b]
        if a in BORRAR_TITULO:
            if piezas and piezas[-1]["obra"] == carpeta:
                piezas[-1]["lineas"] += [""] + lineas[1:]
            continue
        pz = dict(obra=carpeta, fecha=fecha, lineas=lineas, cab=a, pref=a in PREFACIO)
        ant = piezas[-1] if piezas and piezas[-1]["obra"] == carpeta else None
        chars = sum(len(x) + 1 for x in lineas)
        es_cap = re.match(r"## (CHAP|Chap|SERMON|Sermon)", L[a - 1])
        if ant and (a in JUNTAR or (ant["pref"] and pz["pref"])
                    or (chars < PEQUENA and not es_cap and not pz["pref"] and not ant["pref"] and a not in SEPARAR)):
            ant["lineas"] += [""] + lineas
            continue
        piezas.append(pz)

nuevas = []
for pz in piezas:
    hecho = False
    for ini, tit in CORTES_TEXTO.items():
        idx = [i for i, l in enumerate(pz["lineas"]) if l.startswith(ini)]
        if idx:
            i = idx[0]
            nuevas.append(dict(pz, lineas=pz["lineas"][:i]))
            nuevas.append(dict(pz, lineas=["## " + tit, ""] + pz["lineas"][i:], pref=False, cab=pz["cab"] + i))
            hecho = True
    if not hecho:
        nuevas.append(pz)
piezas = nuevas

texto, plan = [], []
ids = {(f"{BASE}/{k}" if k else BASE): v for k, v in ID_INICIAL.items()}
for pz in piezas:
    ps = notas_aparte(parrafos(pz["lineas"]))
    if not ps:
        continue
    total = sum(len(p) for p in ps)
    partes = [ps]
    if total > GRANDE:
        n = math.ceil(total / PARTE)
        partes, actual, acum = [], [], 0
        objetivo = total / n
        for i, p in enumerate(ps):
            actual.append(p)
            acum += len(p)
            sig = ps[i + 1] if i + 1 < len(ps) else None
            meta = objetivo * (len(partes) + 1)
            if (len(partes) < n - 1 and acum >= meta and sig is not None
                    and not re.match(r"\[\d+\] ", sig) and not p.startswith("#")
                    and (sig.startswith("### ") or (acum >= meta + 12000 and not sig.startswith("#"))
                         or acum >= meta)):
                partes.append(actual); actual = []
        if actual:
            partes.append(actual)
    d = f"{BASE}/{pz['obra']}" if pz["obra"] else BASE
    base_tit = titulo_ingles(ps[0]) if ps[0].startswith("## ") else "Untitled"
    for k, parte in enumerate(partes):
        es_titulo = parte[0].startswith("## ")
        if pz["pref"]:
            idp = "0"
        else:
            ids[d] = ids.get(d, 0) + 1
            idp = romano(ids[d])
        tit = base_tit if len(partes) == 1 else f"{base_tit} (Part {k + 1})"
        vistos = []
        for p in parte:
            cuerpo_p = re.sub(r"^\[\d+\] ", "", p)  # también las llamadas dentro de una nota al pie de Grosart
            vistos += [int(x) for x in re.findall(r"\[(\d+)\]", cuerpo_p) if int(x) in NOTAS_LETRA and int(x) not in vistos]
        for x in vistos:
            parte = parte + NOTAS_LETRA[x]
        texto.append("@@SERMON@@\n\n" + "\n\n".join(parte))
        plan.append(dict(destino=d, fecha=pz["fecha"], id=idp, saltar=1 if es_titulo else 0, versiculo=None,
                         titulo_original=tit, linea=pz["cab"], inicio=parte[0][:100]))

os.makedirs(SALIDA, exist_ok=True)
io.open(f"{SALIDA}/original-marcado.txt", "w", encoding="utf-8", newline="\n").write("\n\n".join(texto) + "\n")
io.open(f"{SALIDA}/plan.json", "w", encoding="utf-8", newline="\n").write(json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
print(len(plan), "piezas;", sum(len(t) for t in texto), "caracteres")
for p, t in zip(plan, texto):
    print(f"{p['destino'].split('/')[-1][:18]:18} {p['id']:6} {len(t) // 1000:4}k {p['saltar']} {p['titulo_original'][:70]}")
