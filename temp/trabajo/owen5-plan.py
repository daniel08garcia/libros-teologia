# Vol. 5 de Owen (Russell, 1826):
#   l. 7-1016: Two Short Catechisms (1645): dedicatoria (7), catecismo menor (39), catecismo mayor caps. I-XXVII.
#   l. 1017-2351: A Display of Arminianism (1643): dedicatoria y «To the Christian Reader» (id 0), caps. I-XIV.
#   l. 2352-4134: Salus Electorum, Sanguis Jesu: or the Death of Death in the Death of Christ (1647):
#       dedicatoria al conde de Warwick y testimonios (id 0), «To the Reader», libros I-IV, testimonios de los
#       antiguos y apéndice contra Sprigge. (El PDF suelto de esta obra no se traduce: es la misma.)
#   l. 4135-fin: Of the Death of Christ, the Price he Paid (1650), respuesta a Baxter.
# No se publican: portadas (l. 1-6, 1093, 4128) ni los encabezados de libro (el libro va en el título).
ORIG = "temp/originales/The Works of John Owen (vol.5).txt"
SALIDA = "temp/trabajo/owen-v5"
OBRAS = [
    (7, 1016, "Dos Catecismos Breves", "1645-01-01"),
    (1017, 2351, "Exposición Del Arminianismo", "1643-01-01"),
    (2352, 4134, "La Muerte De La Muerte En La Muerte De Cristo", "1647-01-01"),
    (4135, 10 ** 9, "Sobre La Muerte De Cristo", "1650-01-01"),
]
REEMPLAZAR = [(4129, "OF THE DEATH OF CHRIST: THE PRICE HE PAID", lambda t: "")]
QUITAR = {1093, 2486, 2688, 2916, 3206}
PREFACIO = {7, 1017, 1033, 2352, 2360}
SEPARAR = {39, 2394, 3969, 4075}
LIBROS = [(2498, "I"), (2690, "II"), (2918, "III"), (3208, "IV")]
# Los capítulos del catecismo mayor (1-6k cada uno) van todos en una sola página.
JUNTAR = {201, 243, 279, 317, 351, 380, 412, 445, 468, 511, 540, 616, 636, 655, 678, 713, 737, 761, 780, 828, 867,
          886, 909, 947, 962, 986}
