# Prepara las Selectae Disputationes Theologicae I de Voetius (latín, 1648; transcritas con ocr.py) para sermones.js.
# Modelo: owen-preparar.py, pero con los datos aquí mismo (es un solo volumen).
# - Una pieza por cada "## " (dedicatoria, prefacio y las 55 disputaciones), con su carpeta y título en español.
# - Las piezas de más de 15 000 palabras se parten en dos, entre párrafos, lo más cerca posible de la mitad
#   (si se puede, delante de un "### " o de un párrafo que empieza con "§").
# - Los párrafos de más de 4 000 caracteres (el impreso tiene párrafos de hasta 50 000) se parten entre oraciones,
#   en trozos de unos 2 500, de preferencia delante de una numeración (1., II., §, Resp., Obj., Probl.).
# Uso: python temp/trabajo/voetius-preparar.py   (escribe temp/trabajo/voetius/original-marcado.txt y plan.json)
import io, json, os, re

ORIG = "temp/originales/[GV] Selectae Disputationes Theologicae (Pars I).txt"
SALIDA = "temp/trabajo/voetius"
BASE = "siglo/XVII/Gisbertus Voetius/Disputaciones Teológicas Selectas"
FECHA = "1648-01-01"
MAX_PALABRAS, MAX_PARRAFO, TROZO = 15000, 4000, 2500

C1 = "De La Razón, La Escritura Y Los Padres"
C2 = "Del Ateísmo"
C3 = "De Dios Y Sus Atributos"
C4 = "De La Trinidad Y De Cristo"
C5 = "De La Creación"
C6 = "De Los Ángeles Y Los Demonios"
C7 = "Del Pecado"
C8 = "Prefacio Y Apéndices"

# (comienzo del título ## en el .txt, carpeta, título en español)
PIEZAS = [
    ("Dedicatoria", C8, "Dedicatoria"),
    ("Praefatio", C8, "Prefacio Al Lector"),
    ("I. ", C1, "De La Razón Humana En Las Cosas De La Fe"),
    ("II. ", C1, "De La Teología Escolástica"),
    ("III. ", C1, "Hasta Dónde Se Extiende La Autoridad De La Escritura"),
    ("IV. ", C1, "De Los Llamados Insolubles De La Escritura"),
    ("V. ", C1, "Del Símbolo Apostólico"),
    ("VI. ", C1, "De Los Padres De La Iglesia I"),
    ("VII. ", C1, "De Los Padres De La Iglesia II"),
    ("VIII. ", C1, "El Nuevo Escepticismo Jesuita"),
    ("IX. ", C2, "Del Ateísmo I"),
    ("X. ", C2, "Del Ateísmo II"),
    ("XI. ", C2, "Del Ateísmo III"),
    ("XII. ", C2, "Del Ateísmo IV"),
    ("XIII. ", C3, "De La Esencia Única Y Simplicísima De Dios"),
    ("XIV. ", C3, "De La Ciencia De Dios"),
    ("XV. ", C3, "De La Ciencia Media I"),
    ("XVI. ", C3, "De La Ciencia Media II"),
    ("XVII. ", C3, "De La Ciencia Media III"),
    ("XVIII. ", C3, "De La Ciencia Media IV"),
    ("XIX. ", C3, "Del Derecho Y La Justicia De Dios"),
    ("XX. ", C3, "Apéndice Sobre El Derecho Y La Justicia De Dios I"),
    ("XXI. ", C3, "Apéndice Sobre El Derecho Y La Justicia De Dios II"),
    ("XXII. ", C3, "Del Poder De Dios I"),
    ("XXIII. ", C3, "Del Poder De Dios II"),
    ("XXIV. ", C3, "Del Poder De Dios III"),
    ("XXV. ", C3, "Del Poder De Dios IV"),
    ("XXVI. ", C4, "Prescripciones Y Antídotos Contra Los Socinianos"),
    ("XXVII. ", C4, "Diatriba De Gomaro Sobre Cristo Autotheos"),
    ("XXVIII. ", C4, "Del Dogma De La Trinidad I"),
    ("XXIX. ", C4, "Del Dogma De La Trinidad II"),
    ("XXX. ", C4, "De La Adoración De Cristo Como Mediador"),
    ("XXXI. ", C4, "Apéndice Sobre La Adoración De Cristo"),
    ("XXXII. ", C5, "De La Creación I"),
    ("XXXIII. ", C5, "De La Creación II"),
    ("XXXIV. ", C5, "De La Creación III"),
    ("XXXV. ", C5, "De La Creación IV"),
    ("XXXVI. ", C5, "De La Creación V"),
    ("XXXVII. ", C5, "De La Creación VI"),
    ("XXXVIII. ", C5, "De La Creación VII"),
    ("XXXIX. ", C5, "De La Creación VIII"),
    ("XL. ", C5, "De La Creación IX"),
    ("XLI. ", C5, "De La Creación X"),
    ("XLII. ", C5, "Apéndice Sobre La Creación I"),
    ("XLIII. ", C5, "Apéndice Sobre La Creación II"),
    ("XLIV. ", C5, "Apéndice Sobre La Creación III"),
    ("XLV. ", C5, "Apéndice Sobre La Creación IV"),
    ("XLVI. ", C6, "De La Jerarquía Celestial Y Los Ángeles Custodios"),
    ("XLVII. ", C6, "De Los Demonios I"),
    ("XLVIII. ", C6, "De Los Demonios II"),
    ("XLIX. ", C6, "De Los Espectros"),
    ("L. ", C6, "De Los Endemoniados I"),
    ("LI. ", C6, "De Los Endemoniados II"),
    ("LII. ", C7, "De Los Usos Accidentales Del Pecado"),
    ("LIII. ", C7, "De La Propagación Del Pecado Original"),
    ("LIV. ", C7, "Respuesta A Las Calumnias Sobre Dios Autor Del Pecado"),
    ("LV. ", C8, "Paralipómenos"),
]


# Pars II (Utrecht, 1655): python temp/trabajo/voetius-preparar.py --pars2  (escribe en temp/trabajo/voetius2)
# Va en la misma obra, con carpetas propias; la dedicatoria y las Addenda van a «Prefacio Y Apéndices» detrás
# de las tres piezas de la Pars I (IDS_INICIO).
IDS_INICIO = {}
if "--pars2" in __import__("sys").argv:
    ORIG = "temp/originales/[GV] Selectae Disputationes Theologicae (Pars II).txt"
    SALIDA = "temp/trabajo/voetius2"
    FECHA = "1655-01-01"
    D1 = "Del Nacimiento Y La Pasión De Cristo"
    D2 = "Del Judaísmo"
    D3 = "Del Mérito De Cristo Y Las Indulgencias"
    D4 = "De La Persona De Cristo Mediador"
    D5 = "De La Regeneración Y La Fe"
    D6 = "De La Iglesia Y Los Gentiles"
    D7 = "Del Papado"
    D8 = "De Los Signos Y Los Milagros"
    D9 = "De La Profecía Y Los Espíritus"
    D10 = "De La Visión De Dios Y Las Últimas Cosas"
    IDS_INICIO = {C8: 3}
    PIEZAS = [
        ("Dedicatoria", C8, "Dedicatoria De La Segunda Parte"),
        ("I. ", D1, "De La Fecha Del Nacimiento De Cristo I"),
        ("II. ", D1, "De La Fecha Del Nacimiento De Cristo II"),
        ("III. ", D2, "De La Venida Del Mesías"),
        ("IV. ", D2, "Del Judaísmo I"),
        ("V. ", D2, "Del Judaísmo II"),
        ("VI. ", D2, "De La Conversión General De Los Judíos"),
        ("VII. ", D2, "Apéndice Sobre La Conversión De Los Judíos"),
        ("VIII. ", D1, "Si Cristo Tuvo Fe Y Cómo Usó Los Sacramentos"),
        ("IX. ", D1, "De La Agonía Y El Desamparo De Cristo"),
        ("X. ", D1, "Apéndice Sobre El Sudor De Sangre"),
        ("XI. ", D1, "Apéndice Sobre El Descenso A Los Infiernos"),
        ("XII. ", D1, "Del Costado Traspasado De Cristo"),
        ("XIII. ", D1, "Suplemento Sobre El Costado Traspasado De Cristo"),
        ("XIV. ", D3, "Problemas Sobre El Mérito De Cristo I"),
        ("XV. ", D3, "Problemas Sobre El Mérito De Cristo II"),
        ("XVI. ", D3, "Problemas Sobre El Mérito De Cristo III"),
        ("XVII. ", D3, "Problemas Sobre El Mérito De Cristo IV"),
        ("XVIII. ", D3, "Problemas Sobre El Mérito De Cristo V"),
        ("XIX. ", D3, "De Las Indulgencias I"),
        ("XX. ", D3, "De Las Indulgencias II"),
        ("XXI. ", D4, "De La Persona De Cristo Mediador I"),
        ("XXII. ", D4, "De La Persona De Cristo Mediador II"),
        ("XXIII. ", D4, "De La Persona De Cristo Mediador III"),
        ("XXIV. ", D4, "Apéndice De Cuestiones Sobre La Persona De Cristo"),
        ("XXV. ", D4, "De Las Predicaciones Y Fórmulas Restrictivas I"),
        ("XXVI. ", D4, "De Las Predicaciones Y Fórmulas Restrictivas II"),
        ("XXVII. ", D5, "Del Estado De Los Elegidos Antes De La Conversión"),
        ("XXVIII. ", D5, "De Los Sordos Y Los Dementes"),
        ("XXIX. ", D5, "De La Regeneración I"),
        ("XXX. ", D5, "De La Regeneración II"),
        ("XXXI. ", D5, "Del Segundo Momento De La Conversión"),
        ("XXXII. ", D5, "De La Sencillez Y La Hipocresía"),
        ("XXXIII. ", D5, "De La Práctica De La Fe"),
        ("XXXIV. ", D5, "De Los Artículos Y Errores Fundamentales"),
        ("XXXV. ", D6, "De Los Prejuicios A Favor De La Verdadera Religión"),
        ("XXXVI. ", D6, "De Los Plantadores De Iglesias"),
        ("XXXVII. ", D6, "De Los Edificadores De Templos Y Fundadores De Colegios"),
        ("XXXVIII. ", D6, "Del Gentilismo Y La Vocación De Los Gentiles I"),
        ("XXXIX. ", D6, "Del Gentilismo Y La Vocación De Los Gentiles II"),
        ("XL. ", D6, "Del Gentilismo Y La Vocación De Los Gentiles III"),
        ("XLI. ", D6, "Del Mahometismo"),
        ("XLII. ", D7, "Inventario De La Iglesia Romana O Papado"),
        ("XLIII. ", D7, "Noticia Crítica Del Papado"),
        ("XLIV. ", D7, "De La Traslación Del Papado De Pedro Al Papa"),
        ("XLV. ", D7, "Método Para Refutar La Pretendida Sucesión Del Papado"),
        ("XLVI. ", D7, "Método Para Demostrar La Novedad Del Papado"),
        ("XLVII. ", D7, "La Fuerza De La Verdad Dentro Del Papado I"),
        ("XLVIII. ", D7, "La Fuerza De La Verdad Dentro Del Papado II"),
        ("XLIX. ", D7, "La Fuerza De La Verdad Dentro Del Papado III"),
        ("L. ", D7, "Si La Fe De Los Papistas Salva O Condena"),
        ("LI. ", D7, "Del Poder Temporal Del Papa I"),
        ("LII. ", D7, "Del Poder Temporal Del Papa II"),
        ("LIII. ", D7, "Si La Sede Romana Es Compatible Con Los Estados Reformados"),
        ("LIV. ", D7, "Apéndice Sobre La Sede Romana Y Los Estados Reformados"),
        ("LV. ", D7, "De La Donación De Constantino"),
        ("LVI. ", D7, "De La Traslación Del Imperio De Los Griegos A Los Francos"),
        ("LVII. ", D8, "De Los Milagros De La Naturaleza, Portentos Y Prodigios I"),
        ("LVIII. ", D8, "De Los Milagros De La Naturaleza, Portentos Y Prodigios II"),
        ("LIX. ", D8, "Del Terror Pánico"),
        ("LX. ", D8, "De Las Señales De Los Tiempos Y Los Presagios De Muerte"),
        ("LXI. ", D8, "De Los Milagros I"),
        ("LXII. ", D8, "De Los Milagros II"),
        ("LXIII. ", D8, "De La Fe De Los Milagros"),
        ("LXIV. ", D8, "De Los Milagros III"),
        ("LXV. ", D8, "De Los Milagros IV"),
        ("LXVI. ", D8, "De La Doncella De Orleans"),
        ("LXVII. ", D9, "De La Profecía"),
        ("LXVIII. ", D9, "Catálogo De Profecías Y Profetas"),
        ("LXIX. ", D9, "De Los Carismas"),
        ("LXX. ", D9, "De La Prueba De Los Espíritus I"),
        ("LXXI. ", D9, "De La Prueba De Los Espíritus II"),
        ("LXXII. ", D9, "Relato Del Espíritu De Presburgo"),
        ("LXXIII. ", D10, "De La Visión De Dios Por Esencia I"),
        ("LXXIV. ", D10, "De La Visión De Dios Por Esencia II"),
        ("LXXV. ", D10, "Del Sujeto Y El Acto Formal De La Bienaventuranza I"),
        ("LXXVI. ", D10, "Del Sujeto Y El Acto Formal De La Bienaventuranza II"),
        ("LXXVII. ", D10, "Del Purgatorio De Los Papistas"),
        ("LXXVIII. ", D10, "Del Reino Milenario"),
        ("LXXIX. ", D10, "Apéndice Sobre El Reino Milenario"),
        ("LXXX. ", C8, "Adiciones De La Segunda Parte"),
    ]


def romano(n):
    out = ""
    for v, s in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                 (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s; n -= v
    return out


# fin de oración: punto, ? o ! (o «:» o «;» si no hay otro), seguido de espacio y de mayúscula, número o §
ORACION = re.compile(r"(?<=[.?!])\s+(?=[A-ZÆŒÀ-Ý§\d(\[])")
ORACION2 = re.compile(r"(?<=[;:])\s+(?=[A-ZÆŒÀ-Ý§\d(\[])")
NUMERACION = re.compile(r"^(§|\d+\.|[IVXL]+\.|\(\d+\.?\)|Resp\b|Obj\b|Probl\b|Quæst|Quaest|Arg\b|Instantia|Consect|Coroll)")
ABREV = re.compile(r"(\b(cap|lib|c|l|p|pag|v|vers|art|q|qu|quæst|disp|sect|tom|part|dist|n|num|fol|col|ed|edit|"
                   r"cit|ibid|loc|thes|tract|sc|scil|i\.e|h\.e|vid|conf|cf|seq|Gen|Exod|Lev|Num|Deut|Jos|Iud|Reg|"
                   r"Paral|Psal|Ps|Prov|Eccl|Esa|Isa|Ier|Jer|Ezech|Dan|Os|Hos|Matth|Marc|Luc|Ioh|Joh|Act|Rom|Cor|"
                   r"Gal|Eph|Ephes|Phil|Col|Thess|Tim|Tit|Hebr|Heb|Jac|Iac|Pet|Apoc|D|S|R|Th|Aug|Thom|Mag|Sent|"
                   r"Resp|Obj|Arg|Probl|Concl|Consect|Coroll|Vlt|Pat|Exercit|Mr|M|Dr|Rev|edit|annot|comment|"
                   r"[A-Z])\.)$")


def oraciones(p):
    """Parte un párrafo en oraciones, sin cortar después de abreviaturas ni números de referencia."""
    trozos = ORACION.split(p)
    res = []
    for t in trozos:
        if res and (ABREV.search(res[-1]) or re.search(r"\b\d+\.$", res[-1]) and re.match(r"\d", t)):
            res[-1] += " " + t
        else:
            res.append(t)
    return res


def partir(p):
    if len(p) <= MAX_PARRAFO or p.startswith("#") or re.match(r"\[\d+\] ", p):
        return [p]
    ors = oraciones(p)
    # oraciones larguísimas: partir también en «;» y «:»
    o2 = []
    for o in ors:
        if len(o) > 2 * TROZO:
            o2.extend(ORACION2.split(o))
        else:
            o2.append(o)
    ors = o2
    res, actual = [], ""
    for i, o in enumerate(ors):
        if not actual:
            actual = o
            continue
        largo = len(actual)
        empieza_num = bool(NUMERACION.match(o))
        if (largo >= TROZO and empieza_num) or largo >= TROZO * 1.5 or (largo >= TROZO * 0.6 and empieza_num and len(o) > 400):
            res.append(actual)
            actual = o
        else:
            actual += " " + o
    if actual:
        # no dejar un resto muy corto
        if res and len(actual) < 600:
            res[-1] += " " + actual
        else:
            res.append(actual)
    return res


T = io.open(ORIG, encoding="utf-8").read()
bloques = re.split(r"^(?=## )", T, flags=re.M)
bloques = [b for b in bloques if b.strip()]
assert len(bloques) == len(PIEZAS), (len(bloques), len(PIEZAS))

texto, plan, ids = [], [], {}
for b, (ini, carpeta, titulo) in zip(bloques, PIEZAS):
    cab = b.split("\n", 1)[0]
    assert cab[3:].startswith(ini), (cab, ini)
    ps0 = [p.strip() for p in re.split(r"\n\s*\n", b) if p.strip()]
    ps = []
    for p in ps0:
        ps.extend(partir(p))
    palabras = sum(len(p.split()) for p in ps)
    partes = [ps]
    if palabras > MAX_PALABRAS:
        mitad = palabras / 2
        acum, mejor = 0, None
        candidatos = []
        for i, p in enumerate(ps):
            acum += len(p.split())
            if i + 1 < len(ps) and not ps[i + 1].startswith("[") and not p.startswith("#"):
                sig = ps[i + 1]
                pref = 0 if sig.startswith("### ") else (1 if sig.startswith("§") else 2)
                candidatos.append((pref, abs(acum - mitad), i + 1))
        # el mejor corte con la preferencia más alta que quede a menos de un 6 % de la mitad
        cerca = [c for c in candidatos if c[1] <= 0.06 * palabras] or candidatos
        corte = min(cerca)[2]
        partes = [ps[:corte], ps[corte:]]
    d = f"{BASE}/{carpeta}"
    titulo_original = cab[3:].strip()
    for k, parte in enumerate(partes):
        ids[d] = ids.get(d, IDS_INICIO.get(carpeta, 0)) + 1
        tit = titulo if len(partes) == 1 else f"{titulo} (Parte {k + 1})"
        tor = titulo_original if len(partes) == 1 else f"{titulo_original} (Pars {k + 1})"
        texto.append("@@SERMON@@\n\n" + "\n\n".join(parte))
        plan.append(dict(destino=d, fecha=FECHA, id=romano(ids[d]), saltar=1 if parte[0].startswith("## ") else 0,
                         versiculo=None, titulo=tit, titulo_original=tor, inicio=parte[0][:100]))

os.makedirs(SALIDA, exist_ok=True)
io.open(f"{SALIDA}/original-marcado.txt", "w", encoding="utf-8", newline="\n").write("\n\n".join(texto) + "\n")
io.open(f"{SALIDA}/plan.json", "w", encoding="utf-8", newline="\n").write(json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
largos = sorted((len(p), p[:50]) for t in texto for p in t.split("\n\n"))
print(len(plan), "piezas;", sum(len(t) for t in texto), "caracteres;", sum(t.count("\n\n") for t in texto), "párrafos aprox.")
print("párrafos más largos:", [x[0] for x in largos[-8:]])
for p, t in zip(plan, texto):
    print(f"{p['destino'].split('/')[-1][:22]:22} {p['id']:6} {len(t) // 1000:4}k {p['saltar']} {p['titulo'][:60]}")
