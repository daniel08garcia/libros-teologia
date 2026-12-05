# Vol. 10 de Owen (Russell, 1826):
#   l. 1-2734: Of Communion with God the Father, Son, and Holy Ghost (1657): prefacio y «To the Reader» (id 0);
#       parte I caps. I-IV; parte II caps. I-III, digresiones I-II, caps. IV-X; parte III caps. I-VIII.
#       Los encabezados de parte (l. 46, 386, 2250) no se publican; la parte va en el título de cada página.
#   l. 2735-3015: A Vindication of some Passages in a Discourse concerning Communion with God (1674), contra
#       William Sherlock.
#   l. 3016-fin: A Brief Declaration and Vindication of the Doctrine of the Trinity (1669): al lector y prefacio
#       (id 0); la doctrina de la Trinidad; de la persona de Cristo; de la satisfacción de Cristo; apéndice.
ORIG = "temp/originales/The Works of John Owen (vol.10).txt"
SALIDA = "temp/trabajo/owen-v10"
OBRAS = [
    (1, 2734, "De La Comunión Con Dios", "1657-01-01"),
    (2735, 3015, "Vindicación Del Discurso Sobre La Comunión Con Dios", "1674-01-01"),
    (3016, 10 ** 9, "Breve Declaración Y Vindicación De La Doctrina De La Trinidad", "1669-01-01"),
]
QUITAR = {1, 46, 386, 2250, 2735, 3016}
PREFACIO = {13, 23, 3028, 3051}
JUNTAR = {2254}
