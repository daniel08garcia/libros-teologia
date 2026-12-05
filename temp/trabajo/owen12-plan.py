# Vol. 12 de Owen (Russell, 1826):
#   l. 1-1792: Christologia (1679): prefacio (l. 5); caps. I-XX (l. 111 es el título repetido).
#   l. 1793-2993: Meditations and Discourses on the Glory of Christ (1684): prefacio al lector (l. 1795); caps. I-XIV
#       (l. 1887 es el título repetido).
#   l. 2994-fin: Meditations ... applied unto unconverted sinners and saints under spiritual decays (1691): al lector
#       (l. 2996); caps. I-II (l. 3000 es el título repetido).
# l. 1689: [ilegible] del escaneo (p. 318, dañada) reconstruido entre corchetes.
ORIG = "temp/originales/The Works of John Owen (vol.12).txt"
SALIDA = "temp/trabajo/owen-v12"
OBRAS = [
    (1, 1792, "Cristología", "1679-01-01"),
    (1793, 2993, "La Gloria De Cristo", "1684-01-01"),
    (2994, 10 ** 9, "La Gloria De Cristo Aplicada A Pecadores Y Santos", "1691-01-01"),
]
QUITAR = {1, 111, 1793, 1887, 2994, 3000}
PREFACIO = {5, 1795, 2996}
