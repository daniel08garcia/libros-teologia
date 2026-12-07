import re
ORIG = "temp/originales/[RS] The Complete Works of Richard Sibbes (vol.1).txt"
SALIDA = "temp/trabajo/sibbes-v1"
# No se publican: dedicatoria de Grosart, Editor's Advertisement y Preface (1-59) ni el apéndice de la memoria
# (1193-1409), como en Brooks.
OBRAS = [
    (60, 1192, "Vida De Richard Sibbes", "1862-01-01"),
    (1410, 1712, "Una Descripción De Cristo", "1639-01-01"),
    (1713, 2580, "La Caña Cascada Y El Pábilo Que Humea", "1630-01-01"),
    (2581, 2725, "La Espada De Los Impíos", "1639-01-01"),
    (2726, 4806, "El Conflicto Del Alma", "1635-01-01"),
    (4807, 5261, "La Seguridad De Los Santos En Tiempos Malos", "1633-01-01"),
    (5262, 5452, "Cristo Es Lo Mejor", "1634-01-01"),
    (5453, 5759, "Los Padecimientos De Cristo Por El Pecado Del Hombre", "1634-01-01"),
    (5760, 10 ** 9, "La Visitación De La Iglesia", "1634-01-01"),
]
QUITAR = {60}            # el título "MEMOIR OF RICHARD SIBBES" solo
PREFACIO = {1713, 2726}  # título, NOTE de Grosart, dedicatoria y "al lector"
JUNTAR = {2891}          # el cap. I del Conflicto va con la introducción ("THE SOUL'S CONFLICT WITH ITSELF.")

_L = open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
for _n, _l in enumerate(_L, 1):
    # capítulos de la memoria, de la Caña cascada y del Conflicto del alma: pasan a "## " para cortar ahí
    if (60 <= _n <= 1192 and _l.startswith("### CHAPTER ")) or \
       (1713 <= _n <= 2580 and _l.startswith("### [CHAPTER ")) or \
       (2726 <= _n <= 4806 and re.match(r"^### (CHAPTER|Chapter) [IVXL]+", _l)):
        REEMPLAZAR.append((_n, "### ", lambda l: "## " + l[4:]))
REEMPLAZAR += [
    (2724, "THE SOUL'S CONFLICT WITH ITSELF, AND VICTORY", lambda l: ""),  # portadilla suelta en las NOTES
    (2871, "### THE SOUL'S CONFLICT WITH ITSELF.", lambda l: "## " + l[4:]),
    (5264, "### CHRIST IS BEST; or,", lambda l: ""),                       # subtítulo repetido
    (6177, "### THE SAINT'S HIDING-PLACE", lambda l: "## " + l[4:]),       # título del sermón IV
    # llamadas a las NOTES que no están impresas (o que el OCR no copió): se ponen junto a lo que la nota comenta
    (2146, "", lambda l: l.replace("at a catch for all", "at a catch (e) for all", 1)),
    (2488, "", lambda l: l.replace("in the original [hebreo],", "in the original [hebreo] (h),", 1)),
    (3501, "", lambda l: l.replace("Galeaceus Caracciolus,", "Galeaceus Caracciolus (d),", 1)),
    (4980, "[471] See original in note g.", lambda l: l.replace("note g.", "note (g).", 1)),
]
