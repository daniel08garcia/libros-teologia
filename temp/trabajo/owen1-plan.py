# Vol. 1 de Owen (Russell, 1826): Memorias de Orme (2.ª ed., 1826; 1.ª, 1820) y sermón fúnebre de Clarkson (1683).
# No se publican: dedicatoria (l. 1), aviso del editor (3), título general (11), lista cronológica (42),
# título "Memoirs of Dr. Owen" (118) ni el apéndice de cartas (2029).
ORIG = "temp/originales/[JO] The Works of John Owen (vol.1).txt"
SALIDA = "temp/trabajo/owen-v1"
OBRAS = [
    (13, 2393, "Vida De John Owen", "1820-01-01"),
    (2394, 10 ** 9, "", "1683-01-01"),
]
REEMPLAZAR = [
    (2394, "## A FUNERAL SERMON[586] ON DR. JOHN OWEN", lambda t: t.replace("[586]", "")),
    (2485, "[586] This Sermon was preached", lambda t: ""),
]
QUITAR = {42, 118, 2029}
PREFACIO = {13}
