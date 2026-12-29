"""sjconsulta_sin_funcionarios.py — versión del cache de sjconsulta sin datos de funcionarios, y la prueba de que
no se pierde nada más (D10, M84)

Lee las carpetas locales de sjconsulta, que tienen la capa funcionarial (quién cargó y modificó cada elemento:
código, apellido, nombre, cargo, estado y fechas), y escribe aparte una versión sin esa capa. No modifica ningún
archivo de las carpetas que lee. No hace pedidos al sitio.

Qué lee
  --crudos DIR …   las descargas de registro entero, sj_AAAAMM_crudo.json (descargar_sjconsulta.py). Por defecto
                   scripts/diagnostico/sjconsulta_v04/ y scripts/diagnostico/sjconsulta_historico/, las que existan.
                   Se pueden leer mientras la descarga sigue: cada archivo se graba entero o no se graba.
  --v03 DIR        el cache de cruce_sjconsulta.py, sj_AAAAMM_v03.json, que es el que leen el cruce y los κ.
                   Por defecto scripts/diagnostico/sjconsulta/.

Qué se saca
  En los crudos, lo mismo que saca `sin_personas` de descargar_sjconsulta.py (toda clave `usuario*` y todo
  objeto con forma de persona) y además las carátulas internas, las claves `caratulaLex`, `caratula` y
  `caratulaFallo` en cualquier nivel (D28). Las carátulas públicas, `autos` y `caratulaWeb`, quedan.
  En el v03, la clave `funcionarial` de cada registro, que es donde cruce_sjconsulta.py guarda esa capa.

Qué escribe. Dos carpetas, las dos locales y gitignoreadas (v0.4): en --destino (por defecto
scripts/diagnostico/sjconsulta_publicable/) solo lo que se puede publicar, y en --revision (por defecto
scripts/diagnostico/sjconsulta_revision/) lo de control, que no se publica: el informe, diferencias_original_limpia.csv,
los resultados por archivo (_parcial/, que tienen las filas de la tabla original) y los temporales (_comparacion/).
En --destino:
  fallos_sjconsulta.csv     la tabla por fallo de tabla_fallos_sjconsulta.py, armada con los registros limpios de
                            todas las carpetas de crudos juntas, con los fallos desde --desde-anio (2006). Sin datos de
                            personas ni texto de sumarios. Los anteriores, o sin año, en fallos_sjconsulta_historico.csv.
  cobertura_por_anio.csv    por año del fallo, desde --desde-anio: filas, sumarios, filas con votos y, para cada columna
                            de la tabla, cuántas filas la traen. Solo cantidades. Lo anterior, en
                            cobertura_por_anio_historico.csv.
  v03/sj_AAAAMM_v03.json    el cache v03 sin la clave `funcionarial`, y casos_sjconsulta.csv armado con él.
  kappa_limpio/             las cuatro salidas de kappa_sjconsulta.py corridas sobre v03/.
  En --revision, informe_sin_funcionarios.txt: lo mismo que imprime, cantidades y nombres de campos, nunca valores.
  Con --copiar-crudos, además, la copia limpia de cada archivo crudo en una carpeta con el nombre de la de origen.
  Pesa casi lo mismo que los originales (los PDF de los fallos van dentro de los sumarios), por eso no es el
  comportamiento por defecto.

Controles (todo tiene que dar IGUAL o 0 para que el resultado sea BIEN)
  1. Qué se sacó. Una comparación independiente de `sin_personas` recorre cada registro original contra su copia
     limpia y cuenta, por ruta de campo, lo que falta en la copia. Cada ruta se clasifica en usuario, persona,
     carátula interna u otro. "otro" tiene que ser 0: es algo que se perdió sin ser de funcionarios. También tiene
     que ser 0 lo que la copia tiene distinto o de más.
  2. Lo que queda. En la copia limpia se cuentan, por ruta, las claves con nombre de dato de persona (apellido,
     nombre, cargo, legajo, usuario, mail…) y los valores con forma de mail o de CUIL. Se informa para mirar; un
     CUIL puede ser el CUIT de una parte dentro del texto de un sumario.
  3. La vista `aplanar` de cada registro, que usan los análisis, es igual con el original y con la copia.
  4. La tabla por fallo es igual, fila por fila y columna por columna.
     (v0.4) Lo que difiere en 3 y 4 se baja hasta el valor y va a diferencias_original_limpia.csv: fuente, archivo,
     id, ruta, clase y los dos valores. Si la ruta pasa por una clave `usuario*` o el valor tiene forma de persona, la
     clase es "funcionario" y los valores van descriptos ("texto de 7 caracteres (letras y cifras)") y no escritos.
     Esas diferencias son lo que se quiso sacar y no cuentan como pérdida; cualquier otra ("otro") da REVISAR.
  5. casos_sjconsulta.csv (unir_sjconsulta.py), que leen kappa_disposicion_via_sj.py, kappa_inconstitucionalidad.py
     y kappa_sjconsulta_posiciones.py, es igual con el v03 original y con el limpio. Como unir_sjconsulta.py escribe en
     la carpeta que lee, se corre sobre una copia del original en revision/_comparacion/, que se borra al terminar.
  6. El cruce y el κ de posiciones (kappa_sjconsulta.py, que usa la lógica de cruce_sjconsulta.py) dan los mismos
     cuatro archivos con el v03 original y con el limpio, salvo la línea de fecha y los sha256 del manifiesto.
     Se informa además si la corrida con el original coincide con lo publicado en output/validacion/.

Sumarios repetidos (v0.10): los sumarios viejos sin mes en la fecha salen en cualquier mes que se pida y quedan en más
de un archivo. En la tabla y en la cobertura cuenta solo la primera aparición, en el orden en que se leen los archivos;
los controles 1 a 3 los siguen mirando todos. Cada repetición se compara con la primera (la fila que daría ese sumario
solo) y sumarios_repetidos.csv dice si es igual. La suma de n_sumarios de la tabla tiene que dar los sumarios distintos.

Uso, desde la raíz del repo:
  python scripts/validacion/sjconsulta_sin_funcionarios.py
  python scripts/validacion/sjconsulta_sin_funcionarios.py --sin-kappa          sin los controles 5 y 6
  python scripts/validacion/sjconsulta_sin_funcionarios.py --crudos DIR --v03 DIR --destino DIR --boot 2000
Sale con 0 si todos los controles dan bien y con 1 si alguno no.

Lo que nunca hace: escribir, mover o borrar algo en las carpetas que lee (se abren solo para leer). Escribe solo en
--destino y en --revision, y borra únicamente sus propios temporales (_comparacion/, en --revision). Si el destino estuviera dentro de una carpeta
que se lee, frena antes de empezar.

Grabado por partes (v0.3): cada archivo crudo deja su resultado en revision/_parcial/<carpeta>/ apenas se termina.
Si la corrida se corta, la siguiente reusa esos resultados y sigue desde el archivo que faltaba. Un resultado se rehace
si el archivo crudo cambió (tamaño o fecha) o si cambió la versión de este script, de descargar_sjconsulta.py o de
tabla_fallos_sjconsulta.py.

Los PDF (v0.3): en los años viejos cada sumario trae el PDF del fallo en base64 (documentoSumario.pdf), repetido en cada
sumario del mismo fallo; un mes puede pesar 2 GB (06/1987, H249). Ningún control ni la tabla leen esos textos, así que al
leer se cambian por la marca "[omitido al leer: N bytes]", en el original y en la copia por igual, antes de convertir
el JSON. El informe dice cuántos fueron. Con --copiar-crudos se leen enteros, porque la copia limpia los lleva.

Avance (v0.2): un renglón con el mes, el archivo, el porcentaje de los MB y el tiempo que falta.
"""
__version__ = "0.11"  # H283 (M84): una carpeta temporal vacía que Windows no deja borrar ya no corta la corrida; si adentro queda algún archivo, frena y dice cuál // 0.10 H282 (M84): un sumario que está en más de un archivo cuenta una sola vez en la tabla y en la cobertura; se compara cada repetición con la primera y se controla que la tabla sume los sumarios distintos // 0.9 M84: --medir-caratulas --ejemplos N muestra en pantalla, y en ningún archivo, N pares de ejemplo (pública e interna) por ruta y clase distinta de las carátulas del propio sumario, elegidos al azar con semilla fija (pedido del operador, para decidir qué carátula sale) // 0.8 M84: --medir-caratulas compara cada carátula con la pública del objeto que la contiene (un fallo citado o un sumario referido tienen la suya) y no con la del sumario que se descargó, y dice si la diferencia es solo de puntuación, espacios o acentos // 0.7 M84: --medir-caratulas mide, sin escribir la copia, qué traen las tres claves de carátula que se sacan (caratulaLex, caratula, caratulaFallo) contra la carátula pública del mismo sumario (caratulaWeb): vacía, igual, distinta, y si la distinta tiene más o menos iniciales; solo cuentas, ningún valor (pedido del operador: no se saca nada sin medir) // 0.6 M84: dice dónde están los sumarios que aparecen en más de un archivo (carpeta y mes de cada aparición), por pares de carpetas y por año, y los lista en revision/sumarios_repetidos.csv (solo el número de sumario y los archivos); no cambia lo calculado por archivo // 0.5 M84: la tabla limpia y la cobertura se parten en desde 2006 (lo que se publica, decisión del operador) y el histórico; los resultados por archivo dependen de VERSION_PARCIAL y no de __version__, así que este cambio no obliga a releer todo // 0.4 M84: los controles 3 y 4 dicen qué difiere campo por campo y lo escriben en diferencias_original_limpia.csv (lo de funcionarios descripto, sin su valor); una diferencia que es solo de la capa funcionarial no cuenta como pérdida // 0.3 M84: graba un resultado por archivo en _parcial/ y una corrida nueva retoma desde ahí; saltea al leer los PDF en base64 (no los usa ningún control ni la tabla) salvo con --copiar-crudos; el tiempo que falta se calcula después de 5 archivos y 50 MB; frena si el destino está dentro de una carpeta que se lee; el v03 original se copia (ya no se vincula) para correr unir // 0.2 M84: muestra el avance de la lectura de los crudos (mes, archivo, % de los MB y tiempo que falta) y avisa antes de cada corrida de unir y del κ; no guarda la copia limpia en memoria si no se pide // 0.1 M84 (D10 b): primera versión. Copia limpia, tabla por fallo y cobertura por año, controles 1 a 6
import argparse, csv, hashlib, json, re, shutil, subprocess, sys, time
from collections import Counter
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
import cruce_sjconsulta as cx  # noqa: E402
import descargar_sjconsulta as ds  # noqa: E402  (sin_personas, aplanar, lectura de las carpetas)
import tabla_fallos_sjconsulta as tf  # noqa: E402  (la tabla por fallo, sin duplicarla)

DIAG = RAIZ / "scripts" / "diagnostico"
CRUDOS_DEFAULT = [ds.CACHE_V04, DIAG / "sjconsulta_historico"]
DESTINO_DEFAULT = DIAG / "sjconsulta_publicable"
REVISION_DEFAULT = DIAG / "sjconsulta_revision"   # v0.4: lo de control, que no se publica
KAPPA = AQUI / "kappa_sjconsulta.py"
UNIR = RAIZ / "scripts" / "analisis" / "unir_sjconsulta.py"
SALIDAS_KAPPA = ("kappa_sjconsulta.csv", "kappa_sjconsulta_matriz.csv", "kappa_sjconsulta_cobertura.csv")

CARATULAS_INTERNAS = {"caratulaLex", "caratula", "caratulaFallo"}   # D28; las públicas son autos y caratulaWeb
CLAVES_V03 = {"funcionarial"}
DESDE_ANIO = 2006   # v0.5, decisión del operador (27/12/2026): se publica desde 2006, los años del corpus; lo anterior irá en un histórico aparte                                       # cruce_sjconsulta.py v0.3, limpiar()
SOSPECHA = re.compile(r"apellido|nombre|cargo|legajo|usuario|operador|responsable|agente|empleado|login|firmante"
                      r"|autor|creadopor|modificadopor|dni|cuil|mail", re.I)
LARGO_MAX = 100_000   # los textos más largos con forma de base64 (los PDF) se saltean al leer; ver leer_crudo


# ------------------------------------------------------------------------------------------ copia limpia

def sin_internas(o):
    """Copia sin las claves de carátula interna, en cualquier nivel."""
    if isinstance(o, dict): return {k: sin_internas(v) for k, v in o.items() if k not in CARATULAS_INTERNAS}
    if isinstance(o, list): return [sin_internas(x) for x in o]
    return o

def limpiar_crudo(reg):
    """Un registro grabado por descargar_sjconsulta.py, sin la capa funcionarial ni las carátulas internas."""
    return sin_internas(ds.sin_personas(reg))

def limpiar_v03(reg):
    """Un registro del cache v03, sin la clave donde cruce_sjconsulta.py guarda la capa funcionarial."""
    return {k: v for k, v in reg.items() if k not in CLAVES_V03}


# ------------------------------------------------------------- control 1: qué falta en la copia (independiente)

CLASES_BIEN = {"usuario", "caratula_interna", "funcionarial_v03"}

def clase(ruta, clave, valor):
    """Por qué se fue lo que falta en la copia. Las clases de CLASES_BIEN son lo que se quiere sacar. Un objeto con
    forma de persona fuera de una clave `usuario*` (persona_fuera_de_usuario) y "otro" piden mirar la ruta: puede
    ser un funcionario guardado con otro nombre o algo que se perdió sin serlo (un ministro, por ejemplo)."""
    clave = str(clave)
    if ds.RE_USUARIO.search(clave) or ds.RE_QUITAR.search(clave): return "usuario"
    if clave in CLAVES_V03: return "funcionarial_v03"
    if clave in CARATULAS_INTERNAS: return "caratula_interna"
    if ds._es_persona(valor): return "usuario" if ds.RE_USUARIO.search(ruta) else "persona_fuera_de_usuario"
    return "otro"

def _igual(a, b):
    return a is b or (type(a) is type(b) and a == b)

def incluido(c, o):
    """True si `c` sale de `o` sacando claves de diccionarios o elementos de listas, sin cambiar nada más."""
    if isinstance(o, dict):
        return isinstance(c, dict) and all(k in o and incluido(v, o[k]) for k, v in c.items())
    if isinstance(o, list):
        if not isinstance(c, list): return False
        j = 0
        for x in o:
            if j < len(c) and incluido(c[j], x): j += 1
        return j == len(c)
    return _igual(c, o)

def comparar(o, c, ruta, falta, distinto):
    """Recorre el original `o` contra la copia `c`. Suma en `falta` lo que la copia no tiene, por (ruta, clase), y en
    `distinto` lo que la copia tiene cambiado o de más, por ruta. No usa sin_personas: es el control de lo que hizo."""
    if isinstance(o, dict):
        if not isinstance(c, dict): distinto[ruta or "(registro)"] += 1; return
        for k in c:
            if k not in o: distinto[f"{ruta}.{k} (de más)"] += 1
        for k, v in o.items():
            r = f"{ruta}.{k}" if ruta else str(k)
            if k in c: comparar(v, c[k], r, falta, distinto)
            else: falta[(r, clase(ruta, k, v))] += 1
    elif isinstance(o, list):
        if not isinstance(c, list): distinto[ruta] += 1; return
        if len(o) == len(c):          # no se sacó ningún elemento: par a par, sin buscar el alineamiento
            for x, y in zip(o, c): comparar(x, y, ruta + "[]", falta, distinto)
            return
        j = 0
        for x in o:
            if j < len(c) and incluido(c[j], x): comparar(x, c[j], ruta + "[]", falta, distinto); j += 1
            else: falta[(ruta + "[]", clase(ruta, "", x))] += 1
        if j < len(c): distinto[f"{ruta}[] (de más)"] += len(c) - j
    elif not _igual(o, c):
        distinto[ruta] += 1


# --------------------------------------------------------------------------- control 2: lo que queda

def revisar_resto(o, ruta, claves, valores):
    """Cuenta en la copia limpia las claves con nombre de dato de persona y los valores con forma de mail o de CUIL."""
    if isinstance(o, dict):
        for k, v in o.items():
            r = f"{ruta}.{k}" if ruta else str(k)
            if SOSPECHA.search(str(k)): claves[r] += 1
            revisar_resto(v, r, claves, valores)
    elif isinstance(o, list):
        for x in o: revisar_resto(x, ruta + "[]", claves, valores)
    elif isinstance(o, str) and len(o) <= LARGO_MAX:
        if "@" in o and ds.RE_MAIL.search(o): valores[(ruta, "mail")] += 1
        if ds.RE_CUIL.search(o): valores[(ruta, "cuil")] += 1


# ---------------------------------------------------------------------------- crudos: tabla y cobertura

def anio(fila):
    """Año del fallo: los cuatro últimos dígitos de la fecha de SJ (dd/mm/aaaa o solo el año)."""
    m = re.search(r"(\d{4})\s*$", str(fila.get("fecha") or ""))
    return m.group(1) if m else "s/d"

def lleno(v): return v not in (None, "", 0, False)

def cobertura(filas):
    """Filas de cobertura_por_anio.csv: una por año, con cantidades."""
    por = {}
    for f in filas.values():
        y = anio(f)
        c = por.setdefault(y, Counter())
        c["filas"] += 1
        c["filas_fallo"] += f["tipo_registro"] == "fallo"
        c["filas_sin_analisis"] += f["tipo_registro"] != "fallo"
        c["sumarios"] += f["n_sumarios"]
        c["con_votos"] += bool(f["n_bloques_voto"] or f["n_votos_ministro"])
        for col in tf.COLUMNAS: c["con_" + col] += lleno(f.get(col))
    cab = ["filas", "filas_fallo", "filas_sin_analisis", "sumarios", "con_votos"] + ["con_" + c for c in tf.COLUMNAS]
    return [{"anio": y, **{k: por[y][k] for k in cab}} for y in sorted(por, key=lambda y: (y == "s/d", y))]

def escribir_csv(ruta, filas):
    with Path(ruta).open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]), lineterminator="\n"); w.writeheader(); w.writerows(filas)

VERSION_PARCIAL = "0.10"   # sube solo cuando cambia lo que se calcula por archivo (procesar_archivo y lo que llama)
RE_LARGO = re.compile(rb'"[A-Za-z0-9+/=\\]{%d,}"' % LARGO_MAX)

def leer_crudo(ruta, entero):
    """Los registros de un archivo crudo. Sin `entero`, cada texto de más de LARGO_MAX caracteres con forma de base64
    (los PDF de los fallos, H249) se reemplaza ANTES de convertir el JSON por la marca "[omitido al leer: N bytes]".
    Así un mes de 2 GB no ocupa varias veces eso en memoria. El reemplazo vale para el original y para la copia por
    igual, así que no cambia ningún control, y la tabla por fallo no lee esos textos. Con `entero` (--copiar-crudos)
    se lee todo, porque la copia limpia tiene que llevar los PDF. Devuelve (registros, textos omitidos, bytes omitidos)."""
    b = Path(ruta).read_bytes()
    n = peso = 0
    if not entero:
        def marca(m):
            nonlocal n, peso; n += 1; peso += len(m.group(0)) - 2
            return b'"[omitido al leer: %d bytes]"' % (len(m.group(0)) - 2)
        b = RE_LARGO.sub(marca, b)
    return json.loads(b.decode("utf-8")), n, peso


# ------------------------------------------------------------------- crudos: un resultado parcial por archivo

def firma(ruta, entero):
    """Lo que tiene que coincidir para reusar el resultado parcial de un archivo: el archivo (tamaño y fecha) y las
    versiones de lo que lo produce. Si la descarga reescribe un mes o cambia lo que se hace con cada archivo, se rehace.
    (v0.5) Lleva VERSION_PARCIAL y no __version__: un cambio que no toca procesar_archivo no obliga a releer todo."""
    st = Path(ruta).stat()
    return [st.st_size, st.st_mtime_ns, VERSION_PARCIAL, tf.__version__, ds.__version__, bool(entero)]

# ------------------------------------------------- controles 3 y 4: qué cambió, campo por campo (v0.4)

NO_ESTA = "(no está en la versión limpia)"
RE_INDICE = re.compile(r"\[\d+\]")

def hojas_distintas(a, b, ruta):
    """(ruta, original, limpia) de cada valor que difiere entre dos objetos, bajando por diccionarios y listas.
    Una clave que la limpia no tiene sale con NO_ESTA. Listas de distinto largo salen enteras."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k, v in a.items():
            r = f"{ruta}.{k}"
            if k in b: yield from hojas_distintas(v, b[k], r)
            else: yield r, v, NO_ESTA
        for k, v in b.items():
            if k not in a: yield f"{ruta}.{k}", NO_ESTA, v
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): yield from hojas_distintas(x, y, f"{ruta}[{i}]")
    elif not _igual(a, b):
        yield ruta, a, b

def de_funcionario(ruta, valor):
    """True si la diferencia es de la capa funcionarial: alguna clave de la ruta es `usuario*` (o de CUIL, mail o
    cuenta) o el valor tiene forma de persona."""
    return any(ds.RE_USUARIO.search(k) or ds.RE_QUITAR.search(k) for k in re.findall(r"[A-Za-z_]\w*", ruta)) or ds._es_persona(valor)

def describir(v):
    """Cómo es un valor, sin mostrarlo: lo que se escribe en lugar de un dato de funcionario."""
    if v == NO_ESTA: return v
    if isinstance(v, dict): return "objeto con las claves " + ", ".join(sorted(map(str, v)))
    if isinstance(v, list): return f"lista de {len(v)}"
    if isinstance(v, bool) or v is None: return repr(v)
    if isinstance(v, (int, float)): return f"número de {len(str(v))} cifras"
    t = str(v)
    forma = "solo letras" if t.isalpha() else "solo cifras" if t.isdigit() else "letras y cifras" if t.isalnum() else "texto"
    return f"texto de {len(t)} caracteres ({forma})"

def mostrar(v):
    if v == NO_ESTA: return v
    t = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return t if len(t) <= 300 else t[:300] + f"… ({len(t)} caracteres)"

def fila_diferencia(fuente, archivo, ident, ruta, a, b):
    """Una fila de diferencias_original_limpia.csv. Lo de funcionarios va descripto, nunca con su valor."""
    func = de_funcionario(ruta, a if a != NO_ESTA else b)
    return {"fuente": fuente, "archivo": archivo, "id": ident, "ruta": ruta,
            "clase": "funcionario" if func else "otro",
            "original": describir(a) if func else mostrar(a), "limpia": describir(b) if func else mostrar(b)}

def diferencias_tabla(filas_o, filas_l):
    """Filas de diferencia entre la tabla original y la limpia. Las columnas *_json se comparan por dentro."""
    out = []
    for k in sorted(set(filas_o) | set(filas_l), key=str):
        a, b = filas_o.get(k), filas_l.get(k)
        ident = (a or b).get("id_fallo_sj") or "/".join(map(str, k))
        if a is None or b is None:
            out.append(fila_diferencia("tabla", "", ident, "(fila)", a or NO_ESTA, b or NO_ESTA)); continue
        for c in tf.COLUMNAS:
            if _igual(a.get(c), b.get(c)): continue
            va, vb = a.get(c), b.get(c)
            if c.endswith("_json"):
                try: va, vb = json.loads(va or "null"), json.loads(vb or "null")
                except ValueError: pass
            out += [fila_diferencia("tabla", "", ident, r, x, y) for r, x, y in hojas_distintas(va, vb, c)]
    return out


def huella(limpio):
    """(v0.10) Resumen de lo que un sumario aporta a la tabla: su clave y la fila que daría él solo. No se compara el
    registro crudo porque el sitio manda algunos objetos enteros la primera vez y después solo su id."""
    sola = {}; tf.sumar(sola, limpio)
    return hashlib.sha256(json.dumps(sorted((str(k), f) for k, f in sola.items()), ensure_ascii=False, sort_keys=True)
                          .encode("utf-8")).hexdigest()[:16]

def ya_contados(ids, vistos):
    """(v0.10) Los sumarios de un archivo que ya estaban en un archivo anterior. De esto depende su resultado parcial."""
    return sorted({i for i in ids if i is not None and i in vistos}, key=str)

def procesar_archivo(ruta, copia, entero, vistos=frozenset()):
    """Controles 1 a 3 y las filas de la tabla (original y limpia) de UN archivo crudo. Si `copia`, graba ahí la copia
    limpia. Los sumarios de `vistos` (los de los archivos anteriores) pasan los controles y no suman a la tabla.
    Devuelve el resultado parcial, que se puede grabar como JSON."""
    regs, omitidos, peso = leer_crudo(ruta, entero)
    falta, distinto, claves, valores, aplanar_dif = Counter(), Counter(), Counter(), Counter(), Counter()
    filas_o, filas_l, limpios, difs, huellas, aca = {}, {}, [], [], [], set()
    for reg in regs:
        limpio = limpiar_crudo(reg)
        if copia: limpios.append(limpio)
        comparar(reg, limpio, "", falta, distinto)
        revisar_resto(limpio, "", claves, valores)
        a, b = ds.aplanar(reg), ds.aplanar(limpio)
        for k in a:
            if not _igual(a[k], b.get(k)):
                aplanar_dif[k] += 1
                difs += [fila_diferencia("aplanar", ruta.name, reg.get("id_sumario"), r, x, y)
                         for r, x, y in hojas_distintas(a[k], b.get(k, NO_ESTA), k)]
        i = reg.get("id_sumario"); huellas.append(huella(limpio))
        if i is not None and (i in vistos or i in aca): continue
        aca.add(i); tf.sumar(filas_o, reg); tf.sumar(filas_l, limpio)
    if copia: cx.grabar(copia, limpios, None)
    par = lambda c: [[*k, n] if isinstance(k, tuple) else [k, n] for k, n in c.items()]
    return {"firma": firma(ruta, entero), "sumarios": len(regs), "ids": [r.get("id_sumario") for r in regs],
            "huellas": huellas, "ya_contados": ya_contados([r.get("id_sumario") for r in regs], vistos),
            "omitidos": omitidos, "omitidos_bytes": peso, "falta": par(falta), "distinto": par(distinto), "claves": par(claves),
            "valores": par(valores), "aplanar": par(aplanar_dif), "diferencias": difs,
            "filas_o": [[list(k), f] for k, f in filas_o.items()], "filas_l": [[list(k), f] for k, f in filas_l.items()]}

def contador(pares, n_claves):
    """Counter desde la lista [[clave…, n]] de un resultado parcial."""
    c = Counter()
    for x in pares: c[tuple(x[:n_claves]) if n_claves > 1 else x[0]] += x[-1]
    return c

def _min(seg): return f"{seg / 3600:.1f} h" if seg >= 5400 else f"{seg / 60:.0f} min"

class Avance:
    """Avance de la lectura de los crudos. En una consola reescribe un renglón con cada archivo; fuera de una consola
    (salida a un archivo) escribe un renglón por año. El porcentaje es de los megabytes, porque los meses pesan muy
    distinto (los PDF van dentro de los sumarios). El tiempo que falta se calcula con el ritmo de lo leído en ESTA
    corrida y recién después de 5 archivos y 50 MB leídos; antes dice "calculando". Lo que ya estaba hecho de una
    corrida anterior cuenta en el porcentaje y no en el ritmo."""

    def __init__(self, archivos, total_bytes):
        self.archivos, self.total = archivos, max(total_bytes, 1)
        self.k, self.hecho, self.leidos, self.bytes_leidos = 0, 0, 0, 0
        self.t0, self.anio, self.consola = time.time(), None, sys.stdout.isatty()

    def archivo(self, mes, tam, reusado, n_sumarios):
        self.k += 1; self.hecho += tam
        if not reusado: self.leidos += 1; self.bytes_leidos += tam
        t = time.time() - self.t0
        if self.leidos >= 5 and self.bytes_leidos >= 50e6:
            falta = "faltan unos " + _min(t / self.bytes_leidos * (self.total - self.hecho))
        else:
            falta = "calculando cuánto falta"
        txt = (f"  {mes[:4]}/{mes[4:]} · archivo {self.k} de {self.archivos} · {100 * self.hecho / self.total:.0f} % de los MB"
               f" · {n_sumarios} sumarios leídos · lleva {_min(t)} · {falta}")
        if self.consola: print("\r" + txt.ljust(120), end="", flush=True)
        elif mes[:4] != self.anio: print(txt, flush=True)
        self.anio = mes[:4]

    def fin(self):
        if self.consola: print(flush=True)

def repetidos_donde(donde, revision, p):
    """(v0.6) Dónde están los sumarios que aparecen en más de un archivo: por par de carpetas y por año del mes de
    cada aparición. Escribe revision/sumarios_repetidos.csv (id_sumario, veces, iguales, archivos). Solo números de
    sumario y nombres de archivo, ningún dato de persona. (v0.10) `donde` trae también la huella de cada aparición:
    `iguales` es 1 si todas aportan lo mismo a la tabla."""
    rep = {i: l for i, l in donde.items() if len(l) > 1}
    por_par, por_anio, mismo_mes = Counter(), Counter(), 0
    for l in rep.values():
        por_par[" y ".join(sorted({c for c, _, _ in l}))] += 1
        anios = sorted({m[:4] for _, m, _ in l})
        por_anio[anios[0] if len(anios) == 1 else f"{anios[0]} a {anios[-1]}"] += 1
        mismo_mes += len({(c, m) for c, m, _ in l}) < len(l)
    p(f"  sumarios repetidos {len(rep)} · por carpetas: {dict(por_par.most_common())}"
      f" · el mismo archivo más de una vez: {mismo_mes}")
    p(f"  por año del archivo (un año, o del primero al último): {dict(sorted(por_anio.items()))}")
    distintas = sum(len({h for _, _, h in l}) > 1 for l in rep.values())
    p(f"  repetidos que no aportan lo mismo en todas sus apariciones (queda la primera): {distintas}")
    with open(revision / "sumarios_repetidos.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n"); w.writerow(["id_sumario", "veces", "iguales", "archivos"])
        for i, l in sorted(rep.items(), key=lambda x: str(x[0])):
            w.writerow([i, len(l), int(len({h for _, _, h in l}) == 1), " | ".join(f"{c}/{m}" for c, m, _ in l)])

def procesar_crudos(carpetas, destino, revision, casos, copiar, desde_anio, p):
    """Controles 1 a 4 sobre los crudos, la tabla limpia y la cobertura por año. Cada archivo deja su resultado en
    revision/_parcial/<carpeta>/ apenas termina; una corrida nueva reusa los que siguen valiendo (ver firma), así que
    un corte pierde a lo sumo el archivo que se estaba leyendo. Devuelve True si todo da bien."""
    lista = [(c, ds._archivos(c, ds.SUFIJO)) for c in carpetas]
    total = sum(r.stat().st_size for _, a in lista for r in a.values())
    p(f"  {sum(len(a) for _, a in lista)} archivos · {total / 1e9:.1f} GB")
    avance = Avance(sum(len(a) for _, a in lista), total)
    falta, distinto, claves, valores, aplanar_dif = Counter(), Counter(), Counter(), Counter(), Counter()
    filas_o, filas_l, ids, omitidos, peso, sumarios, reusados, difs = {}, {}, Counter(), 0, 0, 0, 0, []
    donde = {}   # (v0.6) id_sumario -> [(carpeta, mes, huella)], para ubicar y comparar los repetidos
    for carpeta, archivos in lista:
        parcial = revision / "_parcial" / carpeta.name; parcial.mkdir(parents=True, exist_ok=True)
        if copiar: (destino / carpeta.name).mkdir(parents=True, exist_ok=True)
        for mes, ruta in sorted(archivos.items()):
            guardado, r = parcial / ruta.name, None
            if guardado.exists():
                try:
                    r = ds._json(guardado)
                    if r.get("firma") != firma(ruta, copiar) or r["ya_contados"] != ya_contados(r["ids"], donde): r = None
                except (ValueError, OSError, KeyError): r = None
            reusado = r is not None
            if r is None:
                r = procesar_archivo(ruta, destino / carpeta.name / ruta.name if copiar else None, copiar, donde)
                cx.grabar(guardado, r, None)     # entero o nada: un corte no deja un parcial a medias
            reusados += reusado
            sumarios += r["sumarios"]; omitidos += r["omitidos"]; peso += r["omitidos_bytes"]; ids.update(r["ids"])
            for i, h in zip(r["ids"], r["huellas"]): donde.setdefault(i, []).append((carpeta.name, mes, h))
            falta.update(contador(r["falta"], 2)); distinto.update(contador(r["distinto"], 1))
            claves.update(contador(r["claves"], 1)); valores.update(contador(r["valores"], 2))
            aplanar_dif.update(contador(r["aplanar"], 1)); difs += r["diferencias"]
            for filas, clave in ((filas_o, "filas_o"), (filas_l, "filas_l")):
                for k, f in r[clave]:
                    k = tuple(k)
                    if k in filas: tf.unir_filas(filas[k], f)
                    else: filas[k] = f
            avance.archivo(mes, ruta.stat().st_size, reusado, sumarios)
    avance.fin()
    tf.terminar(filas_o); tf.terminar(filas_l)
    tf.cruzar(filas_o, casos); tf.cruzar(filas_l, casos)

    repetidos = sum(n - 1 for i, n in ids.items() if i is not None and n > 1)
    en_tabla = sum(f["n_sumarios"] for f in filas_l.values()); cierra = en_tabla == sumarios - repetidos
    p(f"  sumarios {sumarios} · en más de un archivo {repetidos} · filas de la tabla {len(filas_l)}"
      f" · archivos reusados de una corrida anterior {reusados}")
    p(f"  sumarios distintos {sumarios - repetidos} · sumarios contados en la tabla {en_tabla}: {'IGUAL' if cierra else 'DISTINTO'}")
    repetidos_donde({i: l for i, l in donde.items() if i is not None}, revision, p)
    p(f"  PDF en base64 salteados al leer, en el original y en la copia por igual: {omitidos} ({peso / 1e9:.2f} GB)"
      + (" (con --copiar-crudos se leen enteros)" if not copiar else ""))
    otro = {k: n for k, n in falta.items() if k[1] not in CLASES_BIEN}
    por_clase = Counter()
    for (_, k), n in falta.items(): por_clase[k] += n
    p(f"\n1. Qué se sacó de los crudos: {len(falta)} rutas de campo (el detalle, ruta · clase: veces, va en el informe)")
    for (r, k), n in sorted(falta.items()): p(f"    {r} · {k}: {n}", solo_informe=True)
    p(f"  por clase: {dict(por_clase)}")
    p(f"  para mirar (persona_fuera_de_usuario u otro): {sum(otro.values())} {sorted({r for r, _ in otro}) if otro else ''}")
    p(f"  distinto o de más en la copia: {sum(distinto.values())} {dict(distinto) if distinto else ''}")
    p("\n2. Lo que queda en la copia limpia (para mirar; ningún valor)")
    p(f"  claves con nombre de dato de persona (ruta: veces): {sum(claves.values())} {dict(sorted(claves.items())) if claves else ''}")
    p(f"  valores con forma de mail o CUIL (ruta, forma: veces): {sum(valores.values())} {dict(sorted(valores.items())) if valores else ''}")
    difs_tabla = diferencias_tabla(filas_o, filas_l)
    todas = difs + difs_tabla
    if todas: escribir_csv(revision / "diferencias_original_limpia.csv", todas)
    def resumen(lista):
        c = Counter((RE_INDICE.sub("[]", d["ruta"]), d["clase"]) for d in lista)
        return " · ".join(f"{r} ({k}): {n}" for (r, k), n in sorted(c.items())) or "ninguna"
    otras = [d for d in todas if d["clase"] != "funcionario"]
    p(f"\n3. aplanar, registros con algún campo distinto (campo: registros): {dict(aplanar_dif) if aplanar_dif else 0}")
    p(f"   qué difiere (ruta, clase: veces): {resumen(difs)}")
    filas_dif = {d["id"] for d in difs_tabla}
    p(f"4. tabla por fallo, filas distintas: {len(filas_dif)} de {len(filas_o)}")
    p(f"   qué difiere (ruta, clase: veces): {resumen(difs_tabla)}")
    p(f"   diferencias que no son de funcionarios: {len(otras)}"
      + (f" · el detalle, valor por valor, en {revision / 'diferencias_original_limpia.csv'}" if todas else ""))

    # v0.5: la tabla y la cobertura se parten en desde_anio en adelante y lo anterior (o sin año), el histórico
    recientes = {k: f for k, f in filas_l.items() if anio(f) != "s/d" and int(anio(f)) >= desde_anio}
    historicas = {k: f for k, f in filas_l.items() if k not in recientes}
    tf.escribir(recientes, destino / tf.SALIDA)
    tf.escribir(historicas, destino / "fallos_sjconsulta_historico.csv")
    p(f"\nTabla limpia: desde {desde_anio}, {len(recientes)} filas en {tf.SALIDA}; antes de {desde_anio} o sin año,"
      f" {len(historicas)} filas en fallos_sjconsulta_historico.csv")
    cob = cobertura(filas_l)
    nuevos = [f for f in cob if f["anio"] != "s/d" and int(f["anio"]) >= desde_anio]
    viejos = [f for f in cob if f not in nuevos]
    if nuevos: escribir_csv(destino / "cobertura_por_anio.csv", nuevos)
    if viejos: escribir_csv(destino / "cobertura_por_anio_historico.csv", viejos)
    p(f"\nCobertura por década (filas · sumarios · con votos · con sentido · con secretaría · con voces del análisis):")
    dec = {}
    for f in cob:
        d = f["anio"][:3] + "0" if f["anio"] != "s/d" else "s/d"
        c = dec.setdefault(d, Counter())
        for k in ("filas", "sumarios", "con_votos", "con_sentido", "con_secretaria", "con_voces_analisis"): c[k] += f[k]
    for d, c in dec.items():
        p(f"  {d}: {c['filas']} · {c['sumarios']} · {c['con_votos']} · {c['con_sentido']} · {c['con_secretaria']} · {c['con_voces_analisis']}")
    return not otro and not distinto and not otras and cierra


# ------------------------------------------------------------------------------------------- v03, κ y unir

def leer_salida(ruta):
    """Las líneas de un CSV de salida sin la línea de comentario (lleva la fecha de la corrida)."""
    return [l for l in Path(ruta).read_text(encoding="utf-8").splitlines() if not l.startswith("#")]

def correr(cmd, p):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        p(f"  ERROR al correr {Path(cmd[1]).name}:\n{(r.stdout or '')[-1500:]}\n{(r.stderr or '')[-1500:]}")
    return r.returncode == 0

def vaciar_temporal(tmp):
    """Borra la carpeta temporal y devuelve los archivos que no se pudieron borrar. Una carpeta vacía que quede (Windows
    puede negarse a borrarla) no molesta, porque se vuelve a usar; un archivo viejo sí, porque se mezclaría."""
    shutil.rmtree(tmp, ignore_errors=True)
    return sorted(f for f in tmp.rglob("*") if not f.is_dir()) if tmp.exists() else []

def copiar_v03(origen, destino):
    """Copia de cada sj_*_v03.json de la carpeta original, para correr unir_sjconsulta.py (que escribe en la carpeta
    que lee) sin escribir nada en la original."""
    destino.mkdir(parents=True, exist_ok=True)
    for f in sorted(origen.glob("sj_*_v03.json")): shutil.copy2(f, destino / f.name)

def procesar_v03(v03, destino, revision, boot, con_kappa, p):
    """Copia limpia del v03 y controles 1, 5 y 6. Devuelve True si todo da bien."""
    archivos = sorted(v03.glob("sj_*_v03.json"))
    if not archivos:
        p(f"  no hay sj_*_v03.json en {v03}: no se hizo"); return False
    limpia = destino / "v03"; limpia.mkdir(parents=True, exist_ok=True)
    falta, distinto, claves, valores, n = Counter(), Counter(), Counter(), Counter(), 0
    avance = Avance(len(archivos), sum(r.stat().st_size for r in archivos))
    for ruta in archivos:
        regs = ds._json(ruta)
        limpios = [limpiar_v03(r) for r in regs]
        for r, l in zip(regs, limpios):
            comparar(r, l, "", falta, distinto); revisar_resto(l, "", claves, valores); n += 1
        cx.grabar(limpia / ruta.name, limpios)
        avance.archivo(re.search(r"sj_(\d{6})_", ruta.name).group(1), ruta.stat().st_size, False, n)
    avance.fin()
    otro = {k: v for k, v in falta.items() if k[1] != "funcionarial_v03"}
    p(f"  {len(archivos)} archivos · {n} registros")
    p(f"1. Qué se sacó (ruta · clase: veces): {dict(falta)} · otra cosa: {sum(otro.values())} · distinto o de más: {sum(distinto.values())}")
    p(f"2. Lo que queda: claves con nombre de dato de persona {dict(claves) if claves else 0} · valores con forma de mail o CUIL {dict(valores) if valores else 0}")
    bien = not otro and not distinto
    if not con_kappa:
        p("5 y 6. No se corrieron (--sin-kappa)."); return bien

    tmp = revision / "_comparacion"
    quedan = vaciar_temporal(tmp)
    if quedan:
        p(f"  ERROR: no se pudieron borrar {len(quedan)} archivos de una corrida anterior en {tmp} (el primero, {quedan[0].name})."
          " Cerrá lo que los tenga abiertos y volvé a correr. Los controles 5 y 6 no se hicieron.")
        return False
    try:
        orig = tmp / "v03_original"; copiar_v03(v03, orig)
        p("  corriendo unir_sjconsulta.py con el original y con el limpio…")
        ok = correr([sys.executable, str(UNIR), "--cache", str(orig)], p) and correr([sys.executable, str(UNIR), "--cache", str(limpia)], p)
        igual_unir = ok and (orig / "casos_sjconsulta.csv").read_bytes() == (limpia / "casos_sjconsulta.csv").read_bytes()
        (limpia / "casos_sjconsulta_funcionarial.csv").unlink(missing_ok=True)   # sin la capa, sale vacía; no sirve
        p(f"5. casos_sjconsulta.csv con el original y con el limpio: {'IGUAL' if igual_unir else 'DISTINTO'}")
        ka, kl = tmp / "kappa_original", destino / "kappa_limpio"
        base = ["--boot", str(boot), "--seed", "42"]
        p(f"  corriendo kappa_sjconsulta.py con el original y con el limpio (bootstrap {boot}; es lo más lento de esta parte)…")
        ok = (correr([sys.executable, str(KAPPA), "--cache", str(v03), "--salida", str(ka)] + base, p)
              and correr([sys.executable, str(KAPPA), "--cache", str(limpia), "--salida", str(kl)] + base, p))
        iguales = {s: ok and leer_salida(ka / s) == leer_salida(kl / s) for s in SALIDAS_KAPPA}
        man = lambda d: [l.split(",")[0] + "," + l.split(",")[-1] for l in leer_salida(d / "sjconsulta_manifest.csv")]
        iguales["sjconsulta_manifest.csv (archivo y registros)"] = ok and man(ka) == man(kl)
        p("6. Cruce y κ de posiciones con el original y con el limpio: "
          + " · ".join(f"{s} {'IGUAL' if v else 'DISTINTO'}" for s, v in iguales.items()))
        if ok:
            pub = RAIZ / "output" / "validacion"
            p("   La corrida con el original, contra lo publicado en output/validacion/: "
              + " · ".join(f"{s} {'igual' if (pub / s).exists() and leer_salida(pub / s) == leer_salida(ka / s) else 'distinto'}"
                           for s in SALIDAS_KAPPA)
              + " (distinto acá no es un error de la copia: el corpus o el cache cambiaron desde la última corrida publicada)")
            for s in SALIDAS_KAPPA:
                if s == "kappa_sjconsulta.csv":
                    total = [l for l in leer_salida(kl / s) if l.startswith("total,")]
                    if total: p(f"   κ total con el limpio (anio,fallos,posiciones,coinciden,acuerdo,kappa,…): {total[0]}")
        return bien and igual_unir and all(iguales.values())
    finally:
        quedan = vaciar_temporal(tmp)
        if quedan: p(f"  AVISO: quedaron {len(quedan)} archivos temporales sin borrar en {tmp}; se pueden borrar a mano.")


# ------------------------------------------- (v0.7) qué traen las carátulas que se sacan, contra la pública

RE_INICIAL = re.compile(r"(?<![A-Za-zÁÉÍÓÚÑÜáéíóúñü])[A-ZÁÉÍÓÚÑÜ]\.")

def _norm(t):
    return " ".join(t.casefold().split()) if isinstance(t, str) else ""

def _letras(t):
    """Solo letras y cifras, sin acentos ni mayúsculas: para ver si dos carátulas difieren solo en la forma."""
    import unicodedata
    t = unicodedata.normalize("NFKD", t.casefold()) if isinstance(t, str) else ""
    return "".join(ch for ch in t if ch.isalnum())

def clase_caratula(valor, publica):
    """Cómo es una carátula interna frente a la pública del mismo sumario. Nunca devuelve el texto."""
    if not isinstance(valor, str) or not valor.strip(): return "vacía"
    if not publica.strip(): return "con texto, sin pública para comparar"
    if _norm(valor) == _norm(publica): return "igual a la pública"
    if _letras(valor) == _letras(publica): return "igual salvo puntuación, espacios o acentos"
    ni, np_ = len(RE_INICIAL.findall(valor)), len(RE_INICIAL.findall(publica))
    if ni < np_: return "distinta, menos iniciales que la pública (puede traer nombres que la pública abrevia)"
    if ni > np_: return "distinta, más iniciales que la pública"
    return "distinta, mismas iniciales"

PUBLICAS = ("caratulaWeb", "autos")

import random

class Ejemplos:
    """(v0.9) Hasta n pares (pública, interna) por ruta y clase, al azar con semilla fija (muestreo de reservorio).
    Solo las clases distintas de las carátulas del propio sumario: las de citas y referencias son de otras causas."""
    def __init__(self, n):
        self.n, self.vistos, self.pares, self.azar = n, Counter(), {}, random.Random(0)
    def mirar(self, ruta, clase, publica, valor):
        if not self.n or not clase.startswith("distinta") or ruta.startswith(("citasRex", "referencias")): return
        k = (ruta, clase); self.vistos[k] += 1; lista = self.pares.setdefault(k, [])
        if len(lista) < self.n: lista.append((publica, valor))
        else:
            j = self.azar.randrange(self.vistos[k])
            if j < self.n: lista[j] = (publica, valor)
    def mostrar(self):
        print("\nEjemplos (solo en pantalla; no quedan en ningún archivo)")
        for (ruta, clase), lista in sorted(self.pares.items()):
            print(f"\n  {ruta} · {clase} · {len(lista)} de {self.vistos[(ruta, clase)]}")
            for pub, val in lista:
                print(f"    pública: {pub.strip()}\n    interna: {val.strip()}\n")

def caratulas_en(o, ruta, publica, cuenta, carpeta, de="del sumario descargado", ejemplos=None):
    """(v0.8) La pública con que se compara es la del objeto más cercano que tiene una (caratulaWeb o autos): un
    fallo citado o un sumario referido es otra causa y trae la suya. `de` dice de dónde salió."""
    if isinstance(o, dict):
        propia = next((o[k] for k in PUBLICAS if isinstance(o.get(k), str) and o[k].strip()), None)
        if propia is not None and ruta: publica, de = propia, "del mismo objeto"
        for k, v in o.items():
            r = f"{ruta}.{k}" if ruta else k
            if k in CARATULAS_INTERNAS:
                clase = clase_caratula(v, publica)
                cuenta[(carpeta, r, f"{clase} (pública {de})")] += 1
                if ejemplos: ejemplos.mirar(r, clase, publica, v)
            else: caratulas_en(v, r, publica, cuenta, carpeta, de, ejemplos)
    elif isinstance(o, list):
        for x in o: caratulas_en(x, ruta + "[]", publica, cuenta, carpeta, de, ejemplos)

def medir_caratulas(carpetas, revision, p, n_ejemplos=0):
    """Lee los crudos (sin los PDF) y cuenta, por carpeta y por ruta, cómo son caratulaLex, caratula y caratulaFallo
    frente a caratulaWeb del mismo sumario. Escribe revision/caratulas_internas.csv. Solo cuentas, ningún texto."""
    lista = [(c, ds._archivos(c, ds.SUFIJO)) for c in carpetas]
    total = sum(r.stat().st_size for _, a in lista for r in a.values())
    p(f"  {sum(len(a) for _, a in lista)} archivos · {total / 1e9:.1f} GB")
    avance, cuenta, sumarios = Avance(sum(len(a) for _, a in lista), total), Counter(), 0
    ejemplos = Ejemplos(n_ejemplos) if n_ejemplos else None
    for carpeta, archivos in lista:
        for mes, ruta in sorted(archivos.items()):
            regs, _, _ = leer_crudo(ruta, False)
            for reg in regs:
                c = reg.get("crudo") if isinstance(reg.get("crudo"), dict) else {}
                caratulas_en(c, "", next((c[k] for k in PUBLICAS if isinstance(c.get(k), str) and c[k].strip()), ""),
                             cuenta, carpeta.name, ejemplos=ejemplos)
            sumarios += len(regs)
            avance.archivo(mes, ruta.stat().st_size, False, sumarios)
    avance.fin()
    p(f"  sumarios {sumarios}")
    p("  carpeta · ruta · cómo es frente a caratulaWeb: veces")
    for (c, r, k), n in sorted(cuenta.items()): p(f"    {c} · {r} · {k}: {n}")
    with open(revision / "caratulas_internas.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n"); w.writerow(["carpeta", "ruta", "clase", "veces"])
        for (c, r, k), n in sorted(cuenta.items()): w.writerow([c, r, k, n])
    p(f"  detalle en {revision / 'caratulas_internas.csv'}")
    if ejemplos: ejemplos.mostrar()

def main():
    ap = argparse.ArgumentParser(description="cache de sjconsulta sin datos de funcionarios (D10, M84)")
    ap.add_argument("--crudos", nargs="*", default=None)
    ap.add_argument("--v03", default=str(cx.CACHE_DEFAULT))
    ap.add_argument("--destino", default=str(DESTINO_DEFAULT))
    ap.add_argument("--revision", default=str(REVISION_DEFAULT))
    ap.add_argument("--casos", default=str(cx.CASOS))
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--sin-kappa", action="store_true")
    ap.add_argument("--copiar-crudos", action="store_true")
    ap.add_argument("--medir-caratulas", action="store_true",
                    help="solo mide qué traen las carátulas que se sacan contra la pública; no escribe la copia ni la tabla")
    ap.add_argument("--ejemplos", type=int, default=0,
                    help="con --medir-caratulas, muestra en pantalla N pares de ejemplo por ruta y clase distinta")
    ap.add_argument("--desde-anio", type=int, default=DESDE_ANIO,
                    help=f"la tabla y la cobertura que se publican van desde este año; lo anterior va aparte (por defecto {DESDE_ANIO})")
    a = ap.parse_args()
    destino, revision = Path(a.destino).resolve(), Path(a.revision).resolve()
    carpetas = [Path(c) for c in a.crudos] if a.crudos is not None else [c for c in CRUDOS_DEFAULT if Path(c).is_dir()]
    for origen in carpetas + [Path(a.v03)]:   # lo que escribe nunca puede ser ni estar dentro de una carpeta que se lee
        o = origen.resolve()
        for d in (destino, revision):
            if d == o or o in d.parents:
                sys.exit(f"ERROR: {d} está dentro de {o}, que es una carpeta que se lee. Elegí otra.")
    if revision == destino or destino in revision.parents:
        sys.exit(f"ERROR: la carpeta de revisión {revision} no puede estar dentro de la que se publica ({destino}).")
    destino.mkdir(parents=True, exist_ok=True); revision.mkdir(parents=True, exist_ok=True)
    L = []
    def p(s="", solo_informe=False):
        L.append(s)
        if not solo_informe: print(s, flush=True)
    p(f"sjconsulta_sin_funcionarios v{__version__} · descargar_sjconsulta v{ds.__version__} · tabla_fallos_sjconsulta v{tf.__version__}"
      f" · destino {destino} · revisión {revision}")
    if a.medir_caratulas:
        p("\nCarátulas que se sacan, contra la carátula pública del mismo sumario (caratulaWeb)")
        medir_caratulas(carpetas, revision, p, a.ejemplos)
        (revision / "informe_caratulas.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
        return 0
    p("\nA. Descargas de registro entero (crudos)")
    bien_c = procesar_crudos(carpetas, destino, revision, a.casos, a.copiar_crudos, a.desde_anio, p) if carpetas else (p("  no hay carpetas de crudos") or False)
    p(f"\nB. Cache v03 ({a.v03})")
    bien_v = procesar_v03(Path(a.v03), destino, revision, a.boot, not a.sin_kappa, p)
    bien = bien_c and bien_v
    p(f"\nResultado: {'BIEN' if bien else 'REVISAR'} (crudos {'bien' if bien_c else 'revisar'} · v03 {'bien' if bien_v else 'revisar'})")
    (revision / "informe_sin_funcionarios.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Informe guardado en {revision / 'informe_sin_funcionarios.txt'}")
    return 0 if bien else 1

if __name__ == "__main__":
    sys.exit(main())
