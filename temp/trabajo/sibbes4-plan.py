import re
ORIG = "temp/originales/[RS] The Complete Works of Richard Sibbes (vol.4).txt"
SALIDA = "temp/trabajo/sibbes-v4"
# No se publica la "Prefatory note" de Grosart al volumen (1-59), como en los otros prefacios del editor.
OBRAS = [
    (60, 533, "La Porción Del Cristiano", "1637-01-01"),
    (534, 766, "La Meta Del Hombre Espiritual", "1637-01-01"),
    (767, 885, "La Recepción Correcta", "1629-01-01"),
    (886, 1545, "La Razón Del Juicio", "1629-01-01"),
    (1546, 2092, "Sí Y Amén", "1638-01-01"),
    (2093, 2676, "Una Mirada Al Cielo", "1638-01-01"),
    (2677, 3908, "La Excelencia Del Evangelio Sobre La Ley", "1639-01-01"),
    (3909, 6087, "Exposición De 2 Corintios Capítulo IV", "1656-01-01"),
    (6088, 10 ** 9, "Las Riquezas De La Iglesia", "1638-01-01"),
]
QUITAR = {1}
PREFACIO = {886, 2093, 3909, 6088}  # título, NOTE de Grosart, dedicatoria y "al lector"

_L = open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
for _n, _l in enumerate(_L, 1):
    if re.match(r"^### (SERMON I+\.|THE [A-Z]+ SERMON\.|VERSES? [\d, -]+\.|HIDDEN SECRETS REVEALED BY THE GOSPEL\.|"
                r"A LEARNED COMMENTARY OR EXPOSITION UPON THE FOURTH CHAPTER OF.*|THE CHURCH'S RICHES BY CHRIST'S POVERTY\.)$", _l):
        REEMPLAZAR.append((_n, "### ", lambda l: "## " + l[4:]))
