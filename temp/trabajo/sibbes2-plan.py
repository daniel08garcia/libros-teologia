import re
ORIG = "temp/originales/[RS] The Complete Works of Richard Sibbes (vol.2).txt"
SALIDA = "temp/trabajo/sibbes-v2"
OBRAS = [
    (1, 2682, "Entrañas Abiertas", "1639-01-01"),
    (2683, 2862, "La Esposa Y Su Ardiente Deseo De Cristo", "1638-01-01"),
    (2863, 3275, "Un Anhelo De Dios", "1639-01-01"),
    (3276, 5665, "El Apóstata Que Vuelve", "1639-01-01"),
    (5666, 10 ** 9, "El Glorioso Banquete Del Evangelio", "1650-01-01"),
]
PREFACIO = {1, 3276, 5666}  # título, NOTE de Grosart y "al lector"

_L = open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
for _n, _l in enumerate(_L, 1):
    # cada sermón de las obras en serie pasa a "## " para cortar ahí
    if (_n < 2711 or 3276 <= _n < 5666 or _n >= 5666) and \
       re.match(r"^### (SERMON I\.|THE [A-Z]+ SERMON\.|THE MARRIAGE FEAST BETWEEN CHRIST AND HIS CHURCH\.)$", _l):
        REEMPLAZAR.append((_n, "### ", lambda l: "## " + l[4:]))
REEMPLAZAR += [
    # llamadas impresas con otra letra (la nota correspondiente lo confirma por la página)
    (1056, "", lambda l: l.replace("stir her up unto it (y)", "stir her up unto it (g)", 1)),
    (2514, "", lambda l: l.replace("as if we were Solifideans (r)", "as if we were Solifideans (v)", 1)),
    (4938, "", lambda l: l.replace("to fearful ends (r)", "to fearful ends (v)", 1)),
]
REEMPLAZAR += [
    # el título de "The Spouse" va antes de su NOTE y su dedicatoria; el "## " repetido de 2711 se quita
    (2683, "THE SPOUSE, HER EARNEST DESIRE AFTER CHRIST.", lambda l: "## " + l),
    (2711, "## THE SPOUSE, HER EARNEST DESIRE AFTER CHRIST.", lambda l: ""),
]
