# Vol. 9 de Owen (Russell, 1826):
#   l. 1-2851: Vindiciæ Evangelicæ (1655), caps. XX-XXXV (siguen del vol. 8: ids desde XXIX) y el apéndice
#       «Of the Death of Christ, and of Justification» (l. 2468) contra Baxter (R. B.).
#   l. 2852-2979: A Review of the Annotations of Hugo Grotius (1656).
#   l. 2980-fin: A Dissertation on Divine Justice (Diatriba de Justitia Divina, 1653; traducción inglesa de 1794):
#       prefacio al lector (id 0) y caps. I-XVIII (parte II desde el cap. VIII).
# No se publican: los títulos de obra (l. 1, 2852, 2980, 3074), la nota del editor de 1826 y la recomendación
# «To the Public» (l. 2980-2993), que no son de Owen, ni el encabezado «Part II» (l. 3779).
# l. 4213: el escaneo (p. 501) tiene un hueco; se completó entre corchetes por el sentido.
ORIG = "temp/originales/The Works of John Owen (vol.9).txt"
SALIDA = "temp/trabajo/owen-v9"
OBRAS = [
    (1, 2851, "El Misterio Del Evangelio Vindicado", "1655-01-01"),
    (2852, 2979, "Revisión De Las Anotaciones De Hugo Grocio", "1656-01-01"),
    (2980, 10 ** 9, "Disertación Sobre La Justicia Divina", "1653-01-01"),
]
QUITAR = {1, 2852, 2980, 2984, 3074, 3779}
JUNTAR = {7}
PREFACIO = {2994}
ID_INICIAL = {"El Misterio Del Evangelio Vindicado": 28}
