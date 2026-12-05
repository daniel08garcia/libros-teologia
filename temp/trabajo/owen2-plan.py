# Vol. 2 de Owen (Russell, 1826): Pneumatologia, libros I-IV (el libro IV sigue en el vol. 3). Primera ed., 1674.
# No se publican: la portada (l. 1) ni los encabezados de libro (57, 429, 746, 1467); el libro va en el título.
ORIG = "temp/originales/The Works of John Owen (vol.2) 1826.txt"
SALIDA = "temp/trabajo/owen-v2"
OBRAS = [(1, 10 ** 9, "Discurso Sobre El Espíritu Santo", "1674-01-01")]
REEMPLAZAR = [
    (1333, "## THE MANNER OF CONVERSION", lambda t: ""),
    (1335, "Explained in", lambda t: ""),
    (1337, "## CHAP. VI. THE INSTANCE OF AUGUSTINE.",
     lambda t: "## CHAP. VI. THE MANNER OF CONVERSION EXPLAINED IN THE INSTANCE OF AUGUSTINE."),
]
QUITAR = {1, 57, 429, 746, 1467}
PREFACIO = {5}
# Libro de cada capítulo (por línea de inicio), para los títulos
LIBROS = [(57, "I"), (429, "II"), (746, "III"), (1467, "IV")]
