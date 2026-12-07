import re
ORIG = "temp/originales/[RS] The Complete Works of Richard Sibbes (vol.5).txt"
SALIDA = "temp/trabajo/sibbes-v5"
# No se publica la "Prefatory note" de Grosart al volumen (1-6).
OBRAS = [
    (7, 430, "La Obra Del Cristiano", "1639-01-01"),
    (431, 697, "De La Providencia De Dios", "1639-01-01"),
    (698, 2380, "Exposición De Filipenses Capítulo III", "1639-01-01"),
    (2381, 2572, "La Redención De Los Cuerpos", "1640-01-01"),
    (2573, 2757, "El Arte Del Contentamiento", "1629-01-01"),
    (2758, 2832, "El Poder De La Resurrección De Cristo", "1638-01-01"),
    (2833, 3029, "La Vida Escondida", "1640-01-01"),
    (3030, 3309, "El Jubileo Espiritual", "1639-01-01"),
    (3310, 3817, "Los Privilegios De Los Fieles", "1638-01-01"),
    (3818, 4415, "El Fin Del Cristiano", "1639-01-01"),
    (4416, 4838, "La Exaltación De Cristo Comprada Por Su Humillación", "1639-01-01"),
    (4839, 5136, "La Vida De Fe", "1629-01-01"),
    (5137, 5397, "La Salvación Aplicada", "1629-01-01"),
    (5398, 5939, "Una Fuente Sellada", "1637-01-01"),
    (5940, 10 ** 9, "La Fuente Abierta", "1638-01-01"),
]
QUITAR = {1}
PREFACIO = {7}
JUNTAR = {456, 3826, 4847}  # la NOTE corta va con el primer sermón o versículo  # título, NOTE de Grosart, dedicatoria y "al lector"

_L = open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
for _n, _l in enumerate(_L, 1):
    if (_n < 698 or _n > 2380) and re.match(r"^### (SERMON I+\.|THE [A-Z]+ SERMON\.|VERSE \d+\.)$", _l):
        REEMPLAZAR.append((_n, "### ", lambda l: "## " + l[4:]))
    elif _n == 5137 and _l == "SALVATION APPLIED.":
        REEMPLAZAR.append((_n, "SALVATION", lambda l: "## " + l))   # comienza la obra; el "###" repetido se quita
    elif _n == 5139 and _l == "### SALVATION APPLIED.":
        REEMPLAZAR.append((_n, "### ", lambda l: ""))
REEMPLAZAR += [(194, "", lambda l: l.replace("saith the Father (b.)", "saith the Father (b).", 1))]  # "(b.)": paréntesis mal cerrado
