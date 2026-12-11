"""Títulos ## / ### de Voetius, Selectae Disputationes Theologicae, pars I (1648).

uso: python voetius-titulos.py temp/trabajo/ocr-voetius-d1 [--aplicar]
     python voetius-titulos.py temp/trabajo/ocr-voetius-d2 --pars2 [--aplicar]   (pars II, 1655: 80 disputaciones)

Sin --aplicar solo lista los cambios. Con --aplicar guarda antes una copia de texto/ en texto-antes-titulos/.

- Cada una de las 55 disputaciones del Index Disputationum (más la dedicatoria y el prefacio) empieza con
  un `## ` de un solo renglón, con el título del índice. El primer bloque de `## ` de la página indicada
  se reemplaza por ese título; si la página no tiene bloque (la disputación empieza en un hueco del
  escaneo o en un párrafo sin marca), el título se inserta en el renglón indicado.
- Todo otro bloque de `## ` seguidos (con renglones en blanco entre medio) se une en un solo `### `.
"""
import os, re, shutil, sys

# página: (título, renglón donde insertar si la página no tiene bloque ##, o None)
DISP = {
    9: ("Dedicatoria a Andreas Rivetus", None),
    11: ("Praefatio ad Lectorem", None),
    53: ("I. De Ratione Humana in Rebus Fidei", None),
    64: ("II. De Theologia Scholastica", "DE THEOLOGIA SCHOLASTICA."),
    81: ("III. De quaestione hac: Quousque se extendat Autoritas Scripturae?", None),
    99: ("IV. De Insolubilibus (ut vocant) Scripturae", None),
    116: ("V. De Symbolo Apostolico", None),
    126: ("VI. De Patribus, seu Antiquae Ecclesiae Doctoribus, pars prima", None),
    149: ("VII. De Patribus, seu Antiquae Ecclesiae Doctoribus, pars altera", None),
    168: ("VIII. Novus Scepticismus Lojoliticus circa Principia fidei Christianae", None),
    176: ("IX. De Atheismo", "DE ATHEISMO."),
    197: ("X. De Atheismo, pars secunda", None),
    211: ("XI. De Atheismo, pars tertia", None),
    228: ("XII. De Atheismo, pars quarta", None),
    285: ("XIII. De Unica et Simplicissima Dei Essentia", None),
    303: ("XIV. De Scientia Dei", None),
    321: ("XV. De Conditionata seu Media in Deo Scientia", None),
    330: ("XVI. De Conditionata seu Media in Deo Scientia, pars secunda", None),
    342: ("XVII. De Conditionata seu Media in Deo Scientia, pars tertia", None),
    366: ("XVIII. De Conditionata seu Media in Deo Scientia, pars quarta", None),
    396: ("XIX. De Jure et Justitia Dei", None),
    421: ("XX. Appendicis ad disputationem de Jure et Justitia Dei pars prima", None),
    436: ("XXI. Appendicis ad disputationem de Jure et Justitia Dei pars secunda", None),
    459: ("XXII. De Potentia Dei, deque possibili et impossibili", None),
    467: ("XXIII. De Potentia Dei, pars secunda", None),
    477: ("XXIV. De Potentia Dei, pars tertia", None),
    491: ("XXV. De Potentia Dei, pars quarta", None),
    503: ("XXVI. Praescriptiones et Antidota generalia pro Christianismo adversus Socinianos", None),
    511: ("XXVII. Francisci Gomari Diatribe de Christo αὐτοθέῳ, cum notis", None),
    536: ("XXVIII. De Necessitate et Utilitate Dogmatis de SS. Trinitate", "De Necessitate & Vtilitate dogmatis de SS. TRINITATE."),
    569: ("XXIX. De Necessitate et Utilitate Dogmatis de SS. Trinitate, pars altera", None),
    599: ("XXX. De quaestione hac: An Christus qua Mediator sit adorandus?", None),
    615: ("XXXI. Appendicis de Adoratione Christi qua Mediatoris pars prima", None),
    631: ("XXXII. De Creatione", None),
    650: ("XXXIII. De Creatione, pars secunda", None),
    676: ("XXXIV. De Creatione, pars tertia", None),
    696: ("XXXV. De Creatione, pars quarta", None),
    714: ("XXXVI. De Creatione, pars quinta", None),
    731: ("XXXVII. De Creatione, pars sexta", None),
    778: ("XXXVIII. De Creatione, pars septima", None),
    805: ("XXXIX. De Creatione, pars octava", "DE"),
    831: ("XL. De Creatione, pars nona", "DE"),
    852: ("XLI. De Creatione, pars decima", None),
    885: ("XLII. Appendix ad disputationes de Creatione prima", 0),
    903: ("XLIII. Appendix ad disputationes de Creatione secunda", None),
    923: ("XLIV. Appendix ad disputationes de Creatione tertia", None),
    941: ("XLV. Appendix ad disputationes de Creatione quarta, continens quaedam Corollaria", None),
    953: ("XLVI. De Hierarchia Caelesti et Angelis Tutelaribus", None),
    987: ("XLVII. De Natura et Operationibus Daemonum", None),
    1014: ("XLVIII. De Natura et Operationibus Daemonum, pars posterior", None),
    1056: ("XLIX. De Spectris", None),
    1088: ("L. De Energumenis", None),
    1108: ("LI. De Energumenis, pars altera", None),
    1131: ("LII. De Peccati Usibus per Accidens", None),
    1150: ("LIII. De Propagatione Peccati Originalis", None),
    1190: ("LIV. Methodus respondendi excerptis et calumniis de Deo autore peccati", None),
    1209: ("LV. Paralipomena quaedam", "Paralipomena quædam, quæ tunc"),
}


DISP2 = {
    13: ("Dedicatoria a Johannes Godtschalck y Anna Maria van Schurman", None),
    19: ("I. De Tempore Nativitatis Christi", None),
    41: ("II. De Tempore Nativitatis Christi, pars altera", None),  # el índice impreso dice 13; empieza en la p. 23
    69: ("III. Ad Genes. 49:10, de Adventu Messiae", None),
    95: ("IV. De Judaismo", None),
    111: ("V. De Judaismo, pars altera", None),
    142: ("VI. De Generali Conversione Judaeorum, ad Rom. 11:25-27", None),
    161: ("VII. De Generali Conversione Judaeorum, appendix", None),
    173: ("VIII. An et qualem Fidem habuerit Christus, et quomodo usus sit Sacramentis", None),
    182: ("IX. De Agonia et Desertione Christi, ad Luc. 22:41-45 et Matth. 27:46", None),
    190: ("X. Appendix de Sudore Sanguineo", None),
    206: ("XI. Appendicula de Descensu ad Inferos", None),
    213: ("XII. De Perfosso Latere Christi, ad Joh. 19:34-37", None),
    236: ("XIII. Auctarium de Perfosso Latere Christi", None),
    246: ("XIV. Problemata de Merito Christi", None),
    256: ("XV. Problemata de Merito Christi, pars secunda", None),
    273: ("XVI. Problemata de Merito Christi, pars tertia", None),
    286: ("XVII. Problemata de Merito Christi, pars quarta", None),
    295: ("XVIII. Problemata de Merito Christi, pars quinta", None),
    304: ("XIX. De Indulgentiis", None),
    309: ("XX. De Indulgentiis, pars altera", None),
    322: ("XXI. De Persona Christi Mediatoris", None),
    331: ("XXII. De Persona Christi Mediatoris, pars secunda", None),
    342: ("XXIII. De Persona Christi Mediatoris, pars tertia", None),
    359: ("XXIV. De Persona Christi Mediatoris, appendix aliquot quaestionum", None),
    380: ("XXV. De Explicatione Praedicationum et Formularum Restrictivarum in Theologia", None),
    401: ("XXVI. De Explicatione Praedicationum et Formularum Restrictivarum, pars secunda", None),
    420: ("XXVII. De Statu Electorum ante Conversionem", None),
    442: ("XXVIII. Appendix Quaestionum de Surdis et Amentibus", None),
    450: ("XXIX. De Regeneratione", None),
    465: ("XXX. De Regeneratione, pars altera", None),
    483: ("XXXI. Appendix de secundo Conversionis Momento", None),
    486: ("XXXII. De Simplicitate et Hypocrisi", None),
    514: ("XXXIII. De Praxi Fidei", None),
    529: ("XXXIV. De Articulis et Erroribus Fundamentalibus", None),
    557: ("XXXV. De Praejudiciis verae Religionis", "Resp. Davide"),
    570: ("XXXVI. De Plantatoribus Ecclesiarum", "Resp. Paulo"),
    591: ("XXXVII. Appendix de Aedificatoribus Templorum, Erectoribus Collegiorum et Fundatoribus Redituum", None),
    597: ("XXXVIII. De Gentilismo et Vocatione Gentium", None),
    619: ("XXXIX. De Gentilismo et Vocatione Gentium, pars secunda", None),
    639: ("XL. De Gentilismo et Vocatione Gentium, pars tertia", None),
    677: ("XLI. De Muhammedismo", None),
    702: ("XLII. Inventarium Ecclesiae Romanae seu Papatus", None),
    705: ("XLIII. Notitia Critica Papatus", None),
    716: ("XLIV. De Translatione Papatus a Petro ad Papam", None),
    724: ("XLV. Methodus elidendi praesumptam Successionem, Antiquitatem et Catholicismum Papatus", None),
    742: ("XLVI. Appendicula de Methodo demonstrandi novitatem Papatus", None),
    744: ("XLVII. Vis Veritatis in ipso Papatu erumpentis, de salute per solam Dei misericordiam in Christo", None),
    760: ("XLVIII. Vis Veritatis in ipso Papatu erumpentis, pars secunda", None),
    774: ("XLIX. Vis Veritatis in ipso Papatu erumpentis, pars tertia", None),
    794: ("L. Quaestio de Fide Papistarum, salutari an damnabili", "QUÆSTIO DE FIDE"),  # el COROLLARIUM de arriba cierra la XLIX
    809: ("LI. Inventarium Controversiarum de Temporali Potestate Papae", None),
    825: ("LII. Inventarium Controversiarum de Temporali Potestate Papae, pars altera", None),
    845: ("LIII. Quaestio an Sedes Romana compatibilis sit cum Politiis Reformatis", None),
    874: ("LIV. Appendix aliquot Problematum de Sede Romana et Politiis Reformatis", None),
    886: ("LV. De Donatione Constantini", None),
    900: ("LVI. Quaestio historico-theologica de Translatione Imperii a Graecis ad Francos", None),
    920: ("LVII. De Signis, prima: de Naturae Miraculis, Ostentis et Prodigiis", None),
    940: ("LVIII. De Naturae Miraculis, Ostentis et Prodigiis, pars altera", None),
    954: ("LIX. Appendix de Panico Terrore", None),
    961: ("LX. De Signis, secunda: de Signis Temporum et Praesagiis Mortis", None),
    982: ("LXI. De Signis, tertia: de Miraculis, prima", None),
    997: ("LXII. De Miraculis, secunda", None),
    1002: ("LXIII. Appendix de Fide Miraculorum", None),
    1011: ("LXIV. De Miraculis, tertia", None),
    1030: ("LXV. De Miraculis, quarta", None),
    1049: ("LXVI. Appendix de Puella Aurelianensi", None),
    1054: ("LXVII. De Signis, quarta: de Prophetia", None),
    1073: ("LXVIII. Index Materiarum et Catalogus aliquot Prophetiarum et Prophetarum", None),
    1104: ("LXIX. De Signis, quinta: de Charismatis", None),
    1118: ("LXX. De Signis, sexta: de Probationibus Spirituum", None),
    1151: ("LXXI. De Probationibus Spirituum, pars altera", None),
    1159: ("LXXII. Narratio Rei admirabilis ad Posonium gestae de Spiritu quodam", None),
    1217: ("LXXIII. Exercitatio ad Thomae Part. 1, Qu. 12, art. 1, de Visione Dei per Essentiam", None),
    1227: ("LXXIV. Exercitatio de Visione Dei per Essentiam, pars posterior", None),
    1241: ("LXXV. Exercitatio ad Thomae I. II., art. 4, de Beatitudinis Subjecto et Actu formali", None),
    1252: ("LXXVI. Exercitatio de Beatitudinis Subjecto et Actu formali, pars secunda", None),
    1264: ("LXXVII. De Papistarum Purgatorio", None),
    1272: ("LXXVIII. Ad Apoc. 20:4-6, de Regno Millenario", "AD APOCALYPS"),  # el EPIGRAMMA de arriba cierra la LXXVII
    1290: ("LXXIX. Appendix ad Disputationem de Regno Millenario", None),
    1296: ("LXXX. Addenda", None),
}


def bloques(lineas):
    """Devuelve [(inicio, fin)] de bloques de renglones '## ' separados solo por renglones en blanco."""
    res, i = [], 0
    while i < len(lineas):
        if lineas[i].startswith('## '):
            j = i
            k = i + 1
            while k < len(lineas):
                if lineas[k].startswith('## '):
                    j = k
                elif lineas[k].strip():
                    break
                k += 1
            res.append((i, j))
            i = j + 1
        else:
            i += 1
    return res


def unir(partes):
    t = ''
    for p in partes:
        p = p.strip()
        if t.endswith('-'):
            t = t[:-1] + p
        else:
            t = (t + ' ' + p).strip()
    return t


def main():
    T = sys.argv[1]
    global DISP
    if '--pars2' in sys.argv:
        DISP = DISP2
    aplicar = '--aplicar' in sys.argv
    D = os.path.join(T, 'texto')
    if aplicar:
        bak = os.path.join(T, 'texto-antes-titulos')
        if not os.path.exists(bak):
            shutil.copytree(D, bak)
    for f in sorted(os.listdir(D)):
        n = int(f[1:5])
        ruta = os.path.join(D, f)
        texto = open(ruta, encoding='utf-8').read()
        cuerpo, sep, notas = texto.partition('---NOTAS---')
        lineas = cuerpo.split('\n')
        bl = bloques(lineas)
        nuevo = list(lineas)
        cambios = []
        disp = DISP.get(n)
        usado = False
        # el bloque de la disputación: el que empieza con el renglón indicado (o el primero)
        objetivo = None
        if disp:
            titulo, marca = disp
            if isinstance(marca, str):
                for a, b in bl:
                    if lineas[a][3:].strip().startswith(marca):
                        objetivo = (a, b)
                        break
            elif marca is None and bl:
                objetivo = bl[0]
        for a, b in reversed(bl):
            partes = [l[3:] for l in lineas[a:b + 1] if l.startswith('## ')]
            if objetivo == (a, b):
                rep = ['## ' + disp[0]]
                usado = True
            else:
                rep = ['### ' + unir(partes)]
            cambios.append((a, ' | '.join(partes), rep[0]))
            nuevo[a:b + 1] = rep
        if disp and not usado:
            titulo, marca = disp
            if marca == 0:
                pos = 0
            else:
                pos = next((i for i, l in enumerate(nuevo) if isinstance(marca, str) and l.startswith(marca)), None)
            if pos is None:
                print('OJO p%04d: no encuentro dónde poner «%s»' % (n, titulo))
                continue
            nuevo[pos:pos] = ['## ' + titulo, '']
            cambios.append((pos, '(insertado)', '## ' + titulo))
        if not cambios:
            continue
        for a, antes, despues in sorted(cambios):
            print('p%04d:%d  %s  ->  %s' % (n, a + 1, antes[:70], despues[:90]))
        if aplicar:
            open(ruta, 'w', encoding='utf-8', newline='\n').write('\n'.join(nuevo) + sep + notas)
    faltan = [n for n in DISP if not os.path.exists(os.path.join(D, 'p%04d.txt' % n))]
    if faltan:
        print('OJO faltan páginas:', faltan)


main()
