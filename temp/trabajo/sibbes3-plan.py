import re
ORIG = "temp/originales/[RS] The Complete Works of Richard Sibbes (vol.3).txt"
SALIDA = "temp/trabajo/sibbes-v3"
OBRAS = [(1, 10 ** 9, "Exposición De 2 Corintios Capítulo I", "1655-01-01")]
PREFACIO = {1}  # título, NOTE de Grosart y "al lector" de Manton

_L = open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
for _n, _l in enumerate(_L, 1):
    if re.match(r"^### VERSES? [\d, ]+\.$", _l):  # cada versículo es una pieza
        REEMPLAZAR.append((_n, "### ", lambda l: "## " + l[4:]))
    elif _l.startswith("A COMMENTARY UPON THE FIRST CHAPTER OF THE SECOND EPISTLE"):  # comienza el v. 1
        REEMPLAZAR.append((_n, "A COMMENTARY", lambda l: "## " + l))
REEMPLAZAR += [
    # llamadas a las NOTES que el OCR leyó con una letra (doble/triple) de menos o sin paréntesis bien cerrados;
    # la página de la nota y la cita lo confirman
    (2000, "", lambda l: l.replace("that he hath promised' (w)", "that he hath promised' (aa)", 1)),
    (2092, "", lambda l: l.replace("It is a seizon (x)", "It is a seizon (bb)", 1)),
    (3890, "", lambda l: l.replace("to trust in good works is damnable' (nn)", "to trust in good works is damnable' (uu)", 1)),
    (4030, "", lambda l: l.replace("the philosophers had, as I said,", "the philosophers had, as I said (ww),", 1)),
    (4094, "", lambda l: l.replace("(xx.)", "(xx).", 1)),
    (5234, "", lambda l: l.replace("as Damascene's speech is (III)", "as Damascene's speech is (lll)", 1)),
    (5438, "", lambda l: l.replace("before Luther's time or no,[210]", "before Luther's time or no (sss),[210]", 1)),
    (5537, "", lambda l: l.replace("diversity in reading the words (vv)", "diversity in reading the words (vvv)", 1)),
    (6218, "", lambda l: l.replace("but for truth ([griego])", "but for truth ([griego]) (yyy)", 1)),
]
REEMPLAZAR += [(3904, "", lambda l: l.replace("the philosophers to call them ([griego])", "the philosophers to call them ([griego]) (vv)", 1))]
