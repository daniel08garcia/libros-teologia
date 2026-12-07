import re
ORIG = "temp/originales/[RS] The Complete Works of Richard Sibbes (vol.7).txt"
SALIDA = "temp/trabajo/sibbes-v7"
# No se publica la "Prefatory Note" de Grosart (1-20).
OBRAS = [
    (21, 163, "El Deseo De Balaam", "1640-01-01"),
    (164, 348, "El Constructor Sin Éxito", "1640-01-01"),
    (349, 560, "La Vanidad De La Criatura", "1629-01-01"),
    (561, 724, "El Remedio Del Desaliento", "1629-01-01"),
    (725, 830, "La Felicidad Del Santo", "1637-01-01"),
    (831, 966, "La Conclusión De David", "1639-01-01"),
    (967, 1098, "La Negrura De La Iglesia", "1629-01-01"),
    (1099, 1416, "El Milagro De Los Milagros", "1638-01-01"),
    (1417, 1523, "La Piedra De Toque De La Regeneración", "1629-01-01"),
    (1524, 1647, "El Labrador Prudente", "1629-01-01"),
    (1648, 1877, "La Misericordia Sin Igual", "1629-01-01"),
    (1878, 2002, "El Sol De Justicia", "1639-01-01"),
    (2003, 2792, "Meditaciones Divinas Y Santas Contemplaciones", "1638-01-01"),
    (2793, 3066, "El Nudo De La Oración Desatado", "1629-01-01"),
    (3067, 3118, "La Perla Preciosa", "1637-01-01"),
    (3119, 3298, "El Antídoto Del Pecado", "1629-01-01"),
    (3299, 3422, "El Éxito Del Evangelio", "1637-01-01"),
    (3423, 3550, "La Elección De María", "1637-01-01"),
    (3551, 3702, "La Vigilancia Del Cristiano", "1639-01-01"),
    (3703, 3862, "La Venida De Cristo", "1639-01-01"),
    (3863, 4120, "La Resurrección General", "1629-01-01"),
    (4121, 4373, "Los Dos Últimos Sermones", "1636-01-01"),
    (4374, 4497, "El Privilegio Del Santo", "1638-01-01"),
    (4498, 4663, "El Testimonio De La Salvación", "1629-01-01"),
    (4664, 4781, "El Desafío De San Pablo", "1639-01-01"),
    (4782, 4882, "El Hombre Muerto", "1639-01-01"),
    (4883, 4952, "El Peligro De Volver Atrás", "1629-01-01"),
    (4953, 5545, "La Fe Triunfante", "1640-01-01"),
    (5546, 5716, "La Ruina De La Jericó Mística", "1640-01-01"),
    (5717, 5859, "La Demanda De Una Buena Conciencia", "1640-01-01"),
    (5860, 6007, "Un Vislumbre De Gloria", "1629-01-01"),
    (6008, 6119, "El Modelo De La Pureza", "1629-01-01"),
    (6120, 6385, "El Dominio De La Bestia Sobre Los Reyes De La Tierra", "1640-01-01"),
    (6386, 6501, "El Eco De La Iglesia", "1639-01-01"),
    (6502, 6700, "Antídoto Contra El Naufragio De La Fe Y De La Buena Conciencia", "1627-01-01"),
    (6701, 10 ** 9, "Epístola Dedicatoria A Un Sermón De Gataker", "1623-01-01"),
]
JUNTAR = {1107, 4148}  # el primer sermón va con la portada y la NOTE

_L = open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
for _n, _l in enumerate(_L, 1):
    if re.match(r"^### (\(FIRST SERMON\.\)|\(THE SECOND SERMON\.\)|THE FIRST SERMON\.|THE SECOND SERMON\.)$", _l):
        REEMPLAZAR.append((_n, "### ", lambda l: "## " + l[4:]))
def _o(l):  # tres llamadas (o) para la misma nota de Agustín: se deja la primera
    i = l.index(" (o)") + 4
    return l[:i] + l[i:].replace(" (o)", "")
REEMPLAZAR += [
    (419, "", lambda l: l.replace("(a.)", "(a).", 1)),
    (683, "", lambda l: l.replace("The word is 'salvations:'", "The word is 'salvations' (b):", 1)),
    (2647, "", lambda l: l.replace("burdensome hearing (c)", "burdensome hearing (e)", 1)),
    (2924, "", lambda l: l.replace("hath done this (h)", "hath done this (b)", 1)),
    (4045, "", _o),
]
