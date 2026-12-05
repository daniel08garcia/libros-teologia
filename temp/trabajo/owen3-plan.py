# Vol. 3 de Owen (Russell, 1826):
#   l. 1-826: Pneumatologia, libro IV caps. VI-VIII y libro V (sigue del vol. 2; ids desde XXVI).
#   l. 827-1397: The Reason of Faith (1677); sin capítulos en esta edición: el cuerpo se corta en partes.
#   l. 1398-fin: Συνεσις Πνευματικη, or the Causes, Ways, and Means of Understanding the Mind of God (1678).
# No se publican: los encabezados de libro (1, 435) ni las portadas (827, 1398).
ORIG = "temp/originales/The Works of John Owen (vol.3).txt"
SALIDA = "temp/trabajo/owen-v3"
OBRAS = [
    (1, 826, "Discurso Sobre El Espíritu Santo", "1674-01-01"),
    (827, 1397, "La Razón De La Fe", "1677-01-01"),
    (1398, 10 ** 9, "Causas, Modos Y Medios Para Entender La Mente De Dios", "1678-01-01"),
]
QUITAR = {1, 435, 827, 1398}
PREFACIO = {833, 1410}
SEPARAR = {1313}
ID_INICIAL = {"Discurso Sobre El Espíritu Santo": 25}
# Libro de cada capítulo de la Pneumatologia (por línea de inicio), para los títulos
LIBROS = [(11, "IV"), (437, "V")]
