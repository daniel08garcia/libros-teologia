# Vol. 7 de Owen (Russell, 1826):
#   l. 3-1609: The Doctrine of the Saints' Perseverance, caps. XI-XVII (sigue del vol. 6; ids desde XXI).
#   l. 1610-2364: Of the Mortification of Sin in Believers (1656): prefacio y caps. I-XIV.
#   l. 2365-fin: Of Temptation: the Nature and Power of It (1658): «To the Reader» y caps. I-IX.
# No se publican: los títulos de obra (l. 1, 1610) ni la portada de Of Temptation (l. 2344 y su epígrafe, 2346),
# que el OCR dejó al final del último capítulo de Mortification, antes de su bloque de notas.
ORIG = "temp/originales/The Works of John Owen (vol.7).txt"
SALIDA = "temp/trabajo/owen-v7"
OBRAS = [
    (3, 1609, "La Perseverancia De Los Santos", "1654-01-01"),
    (1610, 2364, "La Mortificación Del Pecado En Los Creyentes", "1656-01-01"),
    (2365, 10 ** 9, "De La Tentación", "1658-01-01"),
]
REEMPLAZAR = [
    (2344, "OF TEMPTATION: THE NATURE", lambda t: ""),
    (2346, "Because thou hast kept the word", lambda t: ""),
]
QUITAR = {1610}
PREFACIO = {1612, 2365}
ID_INICIAL = {"La Perseverancia De Los Santos": 20}
