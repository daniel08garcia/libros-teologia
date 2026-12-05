ORIG = "temp/originales/[JO] The Works of John Owen (vol.19).txt"
SALIDA = "temp/trabajo/owen-v19"
# Nueve escritos sobre la iglesia, el cisma y el culto. Fechas: año de publicación.
OBRAS = [
    (1, 255, "Los Deberes De Los Pastores Y Del Pueblo, Distinguidos", "1644-01-01"),
    (256, 899, "Escol, Un Racimo Del Fruto De Canaán", "1648-01-01"),
    (900, 1690, "Del Cisma", "1657-01-01"),
    (1691, 1932, "Revisión De La Verdadera Naturaleza Del Cisma", "1657-06-01"),
    (1933, 2128, "Respuesta Al Tratado Del Señor Cawdrey Sobre El Cisma", "1658-01-01"),
    (2129, 2292, "Dos Cuestiones Sobre El Poder Del Magistrado Supremo En La Religión", "1659-01-01"),
    (2293, 2472, "Discurso Sobre Las Liturgias Y Su Imposición", "1662-01-01"),
    (2473, 3251, "Breve Instrucción Sobre El Culto De Dios", "1667-01-01"),
    (3252, 10 ** 9, "Breve Vindicación De Los Inconformistas Contra El Cargo De Cisma", "1680-01-01"),
]
PREFACIO = {1, 9, 19, 256, 260, 1691, 1695}
# Títulos de obra repetidos sin texto propio.
QUITAR = {34, 900, 902, 1705, 2293, 2473}
# Epígrafe de portada + texto; las tres cuestiones van juntas.
JUNTAR = {1937, 2133, 2265, 3256}


def subtitulo(l):
    return "### " + l[3:]


import io as _io
_L = _io.open(ORIG, encoding="utf-8").read().split("\n")
# En el catecismo, cada "Explication" es un subtítulo dentro de la pieza.
REEMPLAZAR = [(i, "## ", subtitulo) for i, l in enumerate(_L, 1) if l.strip().upper() == "## EXPLICATION."]
