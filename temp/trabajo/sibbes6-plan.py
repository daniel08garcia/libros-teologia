import re
ORIG = "temp/originales/[RS] The Complete Works of Richard Sibbes (vol.6).txt"
SALIDA = "temp/trabajo/sibbes-v6"
OBRAS = [
    (1, 241, "El Fiel Hacedor Del Pacto", "1640-01-01"),
    (242, 986, "La Reforma De Josías", "1629-01-01"),
    (987, 1208, "El Favorito Espiritual Ante El Trono De La Gracia", "1640-01-01"),
    (1209, 1511, "El Buscador Que Halla", "1640-01-01"),
    (1512, 1894, "Rescatado De La Muerte, Con Una Ofrenda De Alabanza", "1638-01-01"),
    (1895, 2135, "Los Consuelos De Los Santos", "1638-01-01"),
    (2136, 2395, "La Queja Y La Confianza De La Iglesia", "1639-01-01"),
    (2396, 2623, "La Inquisición De Dios", "1639-01-01"),
    (2624, 2929, "La Pobreza Rica", "1638-01-01"),
    (2930, 3181, "El Duelo Espiritual", "1629-01-01"),
    (3182, 3396, "La Violencia Victoriosa", "1639-01-01"),
    (3397, 3879, "Las Aclamaciones De Los Ángeles", "1638-01-01"),
    (3880, 4193, "El Trabajo Fructífero Por La Comida Eterna", "1639-01-01"),
    (4194, 4480, "El Amor Sin Igual Y La Morada De Cristo", "1629-01-01"),
    (4481, 5149, "Una Conferencia Celestial", "1654-01-01"),
    (5150, 5494, "El Epitafio Del Rey David", "1639-01-01"),
    (5495, 5774, "La Conversión De Lidia", "1638-01-01"),
    (5775, 10 ** 9, "El Anhelo De La Esposa", "1638-01-01"),
]
PREFACIO = {4481, 5775}  # título, NOTE de Grosart y "al lector"

_L = open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
for _n, _l in enumerate(_L, 1):
    if re.match(r"^### (SERMON [IVX]+\.|THE [A-Z]+ SERMON\.|A HEAVENLY DISCOURSE BETWEEN CHRIST AND MARY, AFTER HIS RESURRECTION\.|"
                r"THE BRIDEGROOM'S PROMISES, AND THE BRIDE'S PRAYER\.)$", _l):
        REEMPLAZAR.append((_n, "### ", lambda l: "## " + l[4:]))
REEMPLAZAR += [
    (4179, "", lambda l: "### NOTES."),  # el OCR no copió el encabezado de las NOTES del Trabajo fructífero
    (3495, "There is some difference in the readings.", lambda l: l.replace("in the readings.", "in the readings (b).", 1)),
]
JUNTAR = {264, 4218}  # el primer sermón de Josías y del Amor sin igual va con su portada
