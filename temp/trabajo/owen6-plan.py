# Vol. 6 de Owen (Russell, 1826): The Doctrine of the Saints' Perseverance Explained and Confirmed (1654),
# respuesta a John Goodwin. Una sola obra.
#   l. 1-2: portada (no se publica). l. 3: dedicatoria a Cromwell, con la dedicatoria a Oxford (l. 15) como
#   subtítulo dentro de la misma página (id 0). l. 75: prefacio al lector (221k: se corta en partes; no va como
#   id 0 para que cada parte tenga su id). Caps. I-X.
ORIG = "temp/originales/The Works of John Owen (vol.6).txt"
SALIDA = "temp/trabajo/owen-v6"
OBRAS = [(3, 10 ** 9, "La Perseverancia De Los Santos", "1654-01-01")]
REEMPLAZAR = [(15, "TO THE RIGHT WORSHIPFUL", lambda t: "## " + t)]
JUNTAR = {15}
PREFACIO = {3}
