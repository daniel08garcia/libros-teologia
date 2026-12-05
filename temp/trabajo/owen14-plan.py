# Vol. 14 de Owen (Russell, 1826):
#   l. 1-2196: A Practical Exposition on the CXXXth Psalm (1668): al lector (l. 7); texto y paráfrasis (l. 13, 17);
#       secciones con títulos descriptivos, sin números de capítulo; las "RULE I-X" (l. 1455-1655) y "RULE I-IV"
#       (l. 1767-1779) van dentro de la sección anterior.
#   l. 2197-2720: A Treatise of the Dominion of Sin and Grace (1688, póstumo): al lector serio (l. 2201, de J. C.);
#       caps. I-VI (l. 2221 es el título repetido).
#   l. 2721-fin: A Humble Testimony unto the Goodness and Severity of God (1681): al lector (l. 2727);
#       el discurso sobre Luc. xiii. 1-5 (l. 2757).
ORIG = "temp/originales/The Works of John Owen (vol.14).txt"
SALIDA = "temp/trabajo/owen-v14"
OBRAS = [
    (1, 2196, "Exposición Del Salmo CXXX", "1668-01-01"),
    (2197, 2720, "El Dominio Del Pecado Y De La Gracia", "1688-01-01"),
    (2721, 10 ** 9, "Un Humilde Testimonio De La Bondad Y Severidad De Dios", "1681-01-01"),
]
QUITAR = {1, 2197, 2221, 2721}
PREFACIO = {7, 2201, 2727}
JUNTAR = {17, 1455, 1481, 1513, 1521, 1545, 1565, 1587, 1599, 1625, 1655, 1767, 1771, 1775, 1779}
