"""correr_candados.py — corre todos los candados del repo y resume PASS o FAIL. Solo lectura.

Junta en un comando los candados que se corren antes de cada commit. Cada uno sigue en su
script, con su versión, y se corre con el mismo comando que se usaba a mano. Este script no
reimplementa ninguno. Solo los llama en orden y mira su código de salida (0 = PASS).

La salida de cada candado (lo que imprime y los CSV que escribe) queda en
output/_tmp_candados/, que el .gitignore ya ignora (regla output/_tmp_*/), así que no aparece en
git status ni en check_allowlist_paths. Al empezar cada corrida se borra lo que hay adentro;
la carpeta misma queda, porque en Windows no se puede borrar mientras algo la tiene abierta
(el Explorador, una terminal parada adentro, el antivirus).

Uso, desde la raíz del repo:
  python scripts/tests/correr_candados.py                    # todos
  python scripts/tests/correr_candados.py --sin regresion    # todos menos el lento (corre la cadena entera)
  python scripts/tests/correr_candados.py --solo doc,allowlist
  python scripts/tests/correr_candados.py --lista            # nombres y comandos, sin correr nada

Mientras corre muestra qué candado va ([3/18]), cuánto lleva, qué porcentaje lleva y cuánto le
falta, y al final del renglón el porcentaje y lo que falta de toda la corrida (v0.14). El porcentaje
y lo que falta salen de lo que tardó cada candado la última vez que dio PASS en este disco
(output/_tmp_tiempos_candados/tiempos.json, local e ignorado por git). En `regresion` se guarda además
en qué segundo llegó a cada paso, así la estimación se corrige si esta vez va más rápido o más lento.
La primera vez, sin tiempos guardados, muestra los segundos y, en `regresion`, el porcentaje de
pasos: tomos procesados por el parser, derivers terminados y comparación con el golden (hoy 55
pasos). El porcentaje no llega a 100 % hasta que el candado termina. El renglón se corta al ancho de
la ventana. Si la salida no va a una consola (por ejemplo, a un archivo), no muestra el avance y
escribe solo el resultado de cada candado.

Sale con 0 si todos dan PASS y con 1 si alguno falla; de los que fallan muestra el final de lo
que imprimieron. Un candado que no se corre por --solo o --sin no cuenta como PASS. El resumen
lo marca como no corrido.

La regresión se saltea cuando no cambió nada de lo que lee la cadena (v0.9). Antes de correrla se
calcula la huella (sha256) de cada archivo que la cadena puede leer: los tomos de corpus/, todo
_meta/, output/localizacion/, output/mapa/, los scripts de scripts/pipeline/, el golden,
check_regresion.py y este script, más las versiones de Python, pandas y numpy. La lista sale de
medir qué archivos abre la cadena (traza de una corrida completa, 28/12/2026) y cubre de más a
propósito (carpetas enteras): sobrar solo hace que corra cuando no hacía falta. Si la huella es igual
a la de la última regresión limpia en este disco, la cadena produciría los mismos catorce CSV y el
candado queda SALTEADA (no PASS), con la fecha y el commit de esa corrida. Si cambió algo, corre
entera y el log dice qué cambió. La huella de la última corrida limpia queda en
output/_tmp_huella_regresion/huella.json, local e ignorada por git; si falta o no se puede leer,
la regresión corre. Solo se guarda si la regresión dio PASS y la huella no cambió mientras corría.
  python scripts/tests/correr_candados.py --forzar-regresion  # la corre aunque nada haya cambiado
"""
__version__ = "0.18"  # H317: candado bases, las dos bases listas para usar contra los archivos de donde salen. Son 18. // 0.17: H314: el renglón de avance se reescribe en su lugar aunque la ventana cambie de tamaño mientras corre. Mismos comandos y mismo criterio de PASS. // 0.16: H310 (D43): candado externos, el sello de los CSV de output/externos/. // 0.15: H308 (M90): los CSV son catorce, con csjn_casos_arbitrariedad.csv. Misma lógica. // 0.14: H278: cada candado muestra su porcentaje y cuánto le falta, y el renglón el total de la corrida, con los tiempos de la última corrida en PASS de este disco (output/_tmp_tiempos_candados/); en la regresión la estimación se corrige con el segundo en que llegó a cada paso. Mismos comandos, mismo orden y mismo criterio de PASS. // 0.13 H276: los derivers corren a la vez y el renglón de cada uno sale cuando termina; el avance cuenta los terminados. // 0.12 H276: el avance de la regresión vuelve a contar los tomos del parser, que en paralelo (parser 57.2) escribe cada tomo con otro formato y dejaba el porcentaje en 0 %; el renglón de avance se corta al ancho de la ventana. // 0.11 H274: suma el candado kappas (16 en total) // 0.10 H265: calcular_huella y diferencias usan huella() y diferencias_huella() de correr_pipeline 1.9, que también las usa en --regolden (una sola versión de cada una); la huella cubre lo mismo que antes. Mismos comandos y mismo criterio de PASS en los 15 // 0.9 pedido del operador (28/12/2026): la regresión se saltea, como SALTEADA y no como PASS, si la huella sha256 de todo lo que lee la cadena (corpus, _meta, localización, mapa, scripts de pipeline, golden, check_regresion, este script) y las versiones de Python, pandas y numpy son iguales a las de la última regresión limpia en este disco (output/_tmp_huella_regresion/, ignorada por git); si cambió algo corre entera y dice qué cambió; --forzar-regresion la corre igual. Mismos comandos y mismo criterio de PASS en los 15 // 0.8 H264: el avance de la regresión toma las etapas de derivación y los CSV de etapas_cadena() de correr_pipeline (antes 5 derivers y "diez CSV" fijos; con 8 etapas pasaba de 100 %); el porcentaje no pasa de 99 hasta el final. Mismos comandos, mismo criterio de PASS // 0.7 H244-24: suma el candado b164 (lo que la regla C del parser 47.6 pasa a editorial tiene que estar leído en el tomo; pedido del operador) // 0.6 H244-23: la descripción de m71 ya no dice cuántos fallos tiene la línea de base (B186 sacó uno; queda en el archivo) // 0.5 H244-22: suma el candado b198 (header del voto contra firma, cada desacuerdo con su lectura en la tabla de correcciones o en b198_conocidas.csv) // 0.4 H244-21: suma el candado m71 (control de palabras de los votos), con su línea de base de 14 fallos // 0.3 H244-12: vacía output/_tmp_candados/ en vez de borrar la carpeta (en Windows, borrar la carpeta falla si algo la tiene abierta), con reintentos y un mensaje que nombra el archivo trabado // 0.2 H244-11: muestra el avance mientras corre ([k/N] y, en regresión, tomos y derivers). Mismos comandos, mismo criterio de PASS // 0.1 H244-09: primera versión, pedido del operador (un solo comando, partes opcionales, salidas en carpeta ignorada)

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "output" / "_tmp_candados"
PY = sys.executable


def candados(out):
    """(nombre, descripción, comando). El orden es el de la corrida: primero los rápidos."""
    casos = "output/parser/csjn_casos.csv"
    return [
        ("allowlist", "rutas permitidas, lo agregado al commit",
         ["scripts/tests/check_allowlist_paths.py"]),
        ("allowlist_todo", "rutas permitidas, todo el repo",
         ["scripts/tests/check_allowlist_paths.py", "--all"]),
        ("append_only", "BITACORA y CHANGELOG solo suman líneas",
         ["scripts/tests/check_append_only_docs.py"]),
        ("version", "un script de la cadena que cambia sube su versión",
         ["scripts/tests/check_version_bump.py"]),
        ("deuda", "tablero de la deuda igual a lo generado",
         ["scripts/auxiliares/generar_tablero_deuda.py", "--check"]),
        ("manifiesto", "disco igual al sello",
         ["scripts/tests/gate_manifiesto.py"]),
        ("externos", "CSV de sjconsulta, estadísticas, acordadas y resoluciones iguales a su sello",
         ["scripts/auxiliares/sellar_externos.py", "--verify"]),
        ("doc", "cifras de README, CODEBOOK, MAPA y Dataverse contra los datos",
         ["scripts/tests/check_documentacion.py"]),
        ("bases", "las dos bases listas para usar, iguales a la unión de los otros CSV",
         ["scripts/tests/check_bases.py"]),
        ("m55", "lista los fallos con 1 o 2 jueces (quórum); frena solo si csjn_casos no tiene 5.894 filas",
         ["scripts/validacion/check_m55_quorum.py", "--casos", casos,
          "--out", str(out / "m55.csv"), "--esperar-filas", "5894"]),
        ("m68", "encabezado de voto o disidencia × posiciones",
         ["scripts/validacion/validar_m68.py", "--baseline", "output/validacion/m68_pool_baseline.csv",
          "--out", str(out / "m68.csv")]),
        ("m68_juez", "lo mismo, juez por juez",
         ["scripts/validacion/validar_m68.py", "--por-juez",
          "--baseline", "output/validacion/m68_por_juez_baseline.csv", "--out", str(out / "m68j.csv")]),
        ("m71", "las palabras de los votos suman wc_votos; los que no cierran están en la línea de base",
         ["scripts/validacion/check_m71_palabras.py", "--baseline", "output/validacion/m71_baseline.csv",
          "--out", str(out / "m71.csv")]),
        ("b198", "header del voto contra firma: cada desacuerdo corregido o declarado con su lectura",
         ["scripts/validacion/check_b198_posiciones.py", "--out", str(out / "b198.csv")]),
        ("b164", "lo que el parser pasa a editorial por no tener firma ni apertura está leído en el tomo",
         ["scripts/validacion/check_b164_editorial.py", "--out", str(out / "b164.csv")]),
        ("b206", "ningún fallo con la firma del fallo anterior",
         ["scripts/validacion/medir_b206.py", "--outputs", "output/parser", "--corpus", "corpus",
          "--out", str(out / "b206.csv"), "--esperar", "0"]),
        ("kappas", "cada κ contra sjconsulta corresponde a los datos publicados",
         ["scripts/validacion/kappas_vigentes.py"]),
        ("regresion", "corre la cadena entera y compara los catorce CSV con el golden (lento)",
         ["scripts/tests/check_regresion.py"]),
    ]


# Avance de `regresion`: check_regresion.py corre la cadena con correr_pipeline.correr(), que
# deja pasar la salida de cada etapa. El parser imprime un renglón por tomo ("  LibroVol….md... N
# fallos → …") y cada etapa empieza con "[run:<etapa>]". La comparación empieza con "── Comparacion".
# Con un proceso el parser escribe "  LibroVol….md... N fallos → …"; en paralelo (parser 57.2, H276),
# "  [k/46,  p %,  s s] LibroVol….md: N fallos → …", en el orden en que terminan. Se cuentan los dos.
_RE_TOMO = re.compile(r"^\s+(?:\[[^\]]*\]\s+)?(LibroVol\S+\.md)(?:\.\.\.|:)")
_RE_TOTAL_TOMOS = re.compile(r"^Archivos a procesar:\s*(\d+)")
_RE_ETAPA = re.compile(r"^\[run:(\w+)\]")
# Etapas de derivación y CSV de la cadena, de la única lista del orquestador (como check_regresion.py).
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import correr_pipeline as _cadena  # noqa: E402

_ETAPA_PARSER, _ETAPAS_DERIVERS = _cadena.etapas_cadena()
_DERIVERS = len(_ETAPAS_DERIVERS)
_N_CSV = len({p.name for _, _, salidas in [_ETAPA_PARSER, *_ETAPAS_DERIVERS] for p in salidas})


# ── Huella de lo que lee la cadena (v0.9) ─────────────────────────────────────────────────────
# La regresión lee lo que lee la cadena (la lista y el cálculo están en correr_pipeline, que los usa
# también en --regolden) y además el golden, check_regresion.py y este script.
HUELLA_DIR = RAIZ / "output" / "_tmp_huella_regresion"   # ignorada por la regla output/_tmp_*/
HUELLA_ARCHIVO = HUELLA_DIR / "huella.json"
_HUELLA_CARPETAS = [*_cadena.HUELLA_CARPETAS, _cadena.GOLDEN_DIR]
_HUELLA_ARCHIVOS = [_cadena.CHECK_REGRESION, Path(__file__).resolve()]


def calcular_huella():
    """Devuelve {"entorno": {...}, "archivos": {ruta relativa: sha256}} y la huella total."""
    return _cadena.huella(_HUELLA_CARPETAS, _HUELLA_ARCHIVOS)


def leer_huella_guardada():
    try:
        g = json.loads(HUELLA_ARCHIVO.read_text(encoding="utf-8"))
        return g if isinstance(g, dict) and isinstance(g.get("archivos"), dict) and g.get("huella") else None
    except (OSError, ValueError):
        return None


def diferencias(datos, guardada):
    """Lista corta de lo que cambió entre la huella actual y la guardada."""
    if guardada is None:
        return ["no hay corrida limpia guardada en este disco"]
    return _cadena.diferencias_huella(datos, guardada)


def _commit():
    try:
        r = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ, capture_output=True,
                           text=True, timeout=10)
        return r.stdout.strip() or "?"
    except (OSError, subprocess.SubprocessError):
        return "?"


def guardar_huella(datos, total):
    HUELLA_DIR.mkdir(parents=True, exist_ok=True)
    registro = {"huella": total, "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "commit": _commit(), "correr_candados": __version__, **datos}
    tmp = HUELLA_ARCHIVO.with_suffix(".tmp")
    tmp.write_text(json.dumps(registro, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8",
                   newline="\n")
    os.replace(tmp, HUELLA_ARCHIVO)


# ── Tiempos de la corrida anterior (v0.14) ─────────────────────────────────────────────────────
# Con lo que tardó cada candado la última vez en este disco se calcula el porcentaje y cuánto falta.
# En la regresión se guarda además en qué segundo llegó a cada paso (tomos, derivers, comparación),
# así el cálculo se corrige si esta vez va más rápido o más lento. Sin corrida anterior no hay
# estimación: se muestran los segundos y, en la regresión, el porcentaje de pasos.
TIEMPOS_DIR = RAIZ / "output" / "_tmp_tiempos_candados"   # ignorada por la regla output/_tmp_*/
TIEMPOS_ARCHIVO = TIEMPOS_DIR / "tiempos.json"


def leer_tiempos():
    try:
        t = json.loads(TIEMPOS_ARCHIVO.read_text(encoding="utf-8"))
        return t if isinstance(t, dict) and isinstance(t.get("candados"), dict) else {"candados": {}}
    except (OSError, ValueError):
        return {"candados": {}}


def guardar_tiempos(tiempos):
    TIEMPOS_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TIEMPOS_ARCHIVO.with_suffix(".tmp")
    tmp.write_text(json.dumps(tiempos, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8",
                   newline="\n")
    os.replace(tmp, TIEMPOS_ARCHIVO)


def _segundos(s):
    s = max(0, int(round(s)))
    return f"{s // 60} min {s % 60:02d} s" if s >= 60 else f"{s} s"


class Estado:
    """Lo que va un candado: cuándo empezó, cuánto tardó la vez anterior y, en la regresión, los pasos."""

    def __init__(self, nombre, k, previo=None, pasos_previos=None):
        self.nombre, self.k = nombre, k
        self.t0 = time.monotonic()
        self.previo = previo                      # segundos de la corrida anterior, o None
        self.pasos_previos = pasos_previos or {}  # {paso: segundo en que llegó, en la corrida anterior}
        self.pasos = {}                           # lo mismo, en esta corrida
        self.tomos_total, self.tomos, self.derivers, self.comparando = 46, 0, 0, False
        self.detalle = ""

    def transcurrido(self):
        return time.monotonic() - self.t0

    def leer(self, linea):
        """Lee un renglón de la regresión y anota el paso al que llegó."""
        m = _RE_TOTAL_TOMOS.match(linea)
        if m:
            self.tomos_total = int(m.group(1))
        m = _RE_TOMO.match(linea)
        if m:
            self.tomos += 1
            self.detalle = f"parser {self.tomos}/{self.tomos_total} tomos"
        m = _RE_ETAPA.match(linea)
        if m and m.group(1) != "parser":
            # Desde correr_pipeline 1.10 (H276) el renglón [run:<etapa>] de un deriver sale cuando
            # termina: se cuentan los terminados.
            self.derivers += 1
            self.detalle = f"derivers {self.derivers}/{_DERIVERS} listos"
        if linea.lstrip().startswith("── Comparacion"):
            self.comparando = True
            self.detalle = f"comparando los {_N_CSV} CSV con el golden"
        paso = self.hechos()
        if paso and str(paso) not in self.pasos:
            self.pasos[str(paso)] = round(self.transcurrido(), 2)

    def hechos(self):
        if self.comparando:
            return self.tomos_total + _DERIVERS
        if self.derivers:
            return self.tomos_total + self.derivers
        return self.tomos

    def total_pasos(self):
        return self.tomos_total + _DERIVERS + 1

    def estimado(self):
        """Segundos que va a tardar en total, según la corrida anterior, o None."""
        if not self.previo:
            return None
        paso = self.hechos()
        antes = self.pasos_previos.get(str(paso))
        if paso and antes and str(paso) in self.pasos and antes > 0:
            # Si a este paso llegó antes o después que la vez anterior, el resto va en la misma proporción.
            return self.previo * self.pasos[str(paso)] / antes
        return self.previo

    def avance(self):
        """(porcentaje, segundos que faltan o None). Nunca da 100 % antes de terminar."""
        est = self.estimado()
        t = self.transcurrido()
        if est:
            return min(99, int(100 * t / est)), max(0.0, est - t)
        if self.nombre == "regresion":
            return min(99, 100 * self.hechos() // self.total_pasos()), None
        return None, None

    def texto(self):
        pct, falta = self.avance()
        partes = [f"{self.transcurrido():6.1f} s"]
        if pct is not None:
            partes.append(f"{pct:3d} %")
        if falta is not None:
            partes.append(f"faltan {_segundos(falta)}")
        if self.detalle:
            partes.append(self.detalle)
        return "  ".join(partes)


class Pantalla:
    """El renglón de avance, que se reescribe en la consola: el candado que corre y el total. Fuera
    de una consola no muestra el avance, solo los renglones finales de cada candado."""

    def __init__(self, total):
        self.total = total
        self.consola = sys.stdout.isatty()
        self.rapido = None       # Estado del candado que corre, si no es la regresión
        self.regresion = None    # Estado de la regresión, cuando corre
        self.falta_pendientes = None  # segundos estimados de los que todavía no empezaron
        self.t0 = time.monotonic()
        self.ancho = 0
        self._lock = threading.Lock()
        self._fin = threading.Event()
        if self.consola:
            threading.Thread(target=self._reloj, daemon=True).start()

    def _reloj(self):
        while not self._fin.wait(1.0):
            self.mostrar()

    def _total(self):
        """(porcentaje, segundos que faltan) de toda la corrida, o (None, None) sin estimación. Los
        candados corren uno detrás del otro: falta lo que le queda al que corre más lo que tardaron la
        vez anterior los que todavía no empezaron."""
        actual = self.rapido or self.regresion
        if self.falta_pendientes is None or actual is None:
            return None, None
        _, falta = actual.avance()
        if falta is None:
            return None, None
        falta += self.falta_pendientes
        t = time.monotonic() - self.t0
        return (min(99, int(100 * t / (t + falta))) if t + falta > 0 else 99), falta

    def mostrar(self):
        if not self.consola:
            return
        partes = []
        for e in (self.rapido, self.regresion):
            if e is not None:
                partes.append(f"[{e.k}/{self.total}] {e.nombre} {e.texto()}")
        pct, falta = self._total()
        if pct is not None:
            partes.append(f"total {pct} %, faltan {_segundos(falta)}")
        texto = "  " + "  ·  ".join(partes)
        with self._lock:
            if not self._fin.is_set():
                self._reescribir(texto)

    def _reescribir(self, texto):
        """Escribe sobre el renglón de avance y tapa lo que sobre del anterior, sin pasar nunca del ancho que
        la ventana tiene en ese momento: un renglón más largo sigue en el de abajo, y el avance se apila."""
        tope = max(20, shutil.get_terminal_size((120, 24)).columns - 1)
        texto = texto[:tope]
        print("\r" + texto.ljust(min(self.ancho, tope)), end="", flush=True)
        self.ancho = len(texto)

    def renglon(self, texto):
        """Imprime el renglón final de un candado, arriba del renglón de avance."""
        with self._lock:
            if self.consola:
                self._reescribir("")
                print("\r", end="")
            print(texto, flush=True)

    def terminar(self):
        self._fin.set()
        if self.consola:
            with self._lock:
                self._reescribir("")
                print("\r", end="", flush=True)


def _vaciar(carpeta, intentos=5, espera=0.5):
    """Deja la carpeta creada y vacía. Devuelve la primera ruta que no se pudo borrar, o None.

    No borra la carpeta misma: en Windows eso falla con WinError 5 si el Explorador, una terminal
    o el antivirus la tienen abierta, aunque esté vacía. Cada archivo se reintenta unas veces,
    porque el antivirus suele soltar un archivo recién escrito en menos de un segundo.
    """
    carpeta.mkdir(parents=True, exist_ok=True)
    for ruta in sorted(carpeta.iterdir(), key=lambda r: r.is_dir()):
        for i in range(intentos):
            try:
                if ruta.is_dir() and not ruta.is_symlink():
                    shutil.rmtree(ruta)
                else:
                    ruta.unlink()
                break
            except FileNotFoundError:
                break
            except PermissionError:
                if i == intentos - 1:
                    return ruta
                time.sleep(espera)
    return None


def _nombres(texto, validos, opcion):
    if texto is None:
        return None
    pedidos = [n.strip() for n in texto.split(",") if n.strip()]
    malos = [n for n in pedidos if n not in validos]
    if malos:
        sys.exit(f"{opcion}: no hay candado llamado {', '.join(malos)}. Los nombres son: {', '.join(validos)}")
    return set(pedidos)


def _correr(cmd, log, env, estado=None, encabezado=None):
    """Corre un candado, guarda lo que imprime en `log` y devuelve (código, renglones)."""
    lineas = [encabezado] if encabezado else []
    with log.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"$ python {' '.join(cmd)}\n\n")
        if encabezado:
            fh.write(encabezado + "\n")
        pr = subprocess.Popen([PY, *cmd], cwd=RAIZ, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                              errors="replace", bufsize=1)
        for linea in pr.stdout:
            fh.write(linea)
            lineas.append(linea)
            if estado is not None:
                estado.leer(linea)
        rc = pr.wait()
    return rc, lineas


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--solo", help="corre solo estos (nombres separados por coma)")
    ap.add_argument("--sin", help="corre todos menos estos (nombres separados por coma)")
    ap.add_argument("--lista", action="store_true", help="muestra nombres y comandos y sale")
    ap.add_argument("--forzar-regresion", action="store_true",
                    help="corre la regresión aunque nada de lo que lee la cadena haya cambiado")
    a = ap.parse_args(argv)
    if a.solo and a.sin:
        sys.exit("--solo y --sin no van juntos")

    todos = candados(SALIDA)
    validos = [n for n, _, _ in todos]
    if a.lista:
        for n, d, cmd in todos:
            print(f"{n:15} {d}\n{'':15} python {' '.join(cmd)}")
        return 0
    solo = _nombres(a.solo, validos, "--solo")
    sin = _nombres(a.sin, validos, "--sin") or set()

    trabado = _vaciar(SALIDA)
    if trabado:
        print(f"No pude borrar {trabado.relative_to(RAIZ).as_posix()}. Algún programa lo tiene abierto, "
              f"por ejemplo Excel con un CSV. Cerralo y volvé a correr.")
        return 2

    # En Windows, un hijo con la salida en un pipe escribe en cp1252 y falla con «κ» o «→»:
    # se le pide UTF-8, que es también como se lee acá.
    # PYTHONUNBUFFERED hace que cada etapa escriba al renglón, así el avance llega mientras corre.
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
    print(f"correr_candados v{__version__} · salidas en {SALIDA.relative_to(RAIZ).as_posix()}/")
    corren = [x for x in todos if not ((solo is not None and x[0] not in solo) or x[0] in sin)]
    total = len(corren)
    numero = {x[0]: i for i, x in enumerate(corren, 1)}
    tiempos = leer_tiempos()
    previos = tiempos["candados"]
    pantalla = Pantalla(total)
    resultados = {}           # nombre: (estado, segundos)
    colas = {}                # nombre: renglones que imprimió, para mostrar el final si falla
    saltada = None

    def regresion():
        """Corre el candado regresion (o lo saltea), con su avance en la pantalla."""
        nonlocal saltada
        n, d, cmd = next(x for x in corren if x[0] == "regresion")
        k = numero[n]
        estado = Estado(n, k, previos.get(n), tiempos.get("regresion_pasos"))
        estado.detalle = "calculando la huella de lo que lee la cadena"
        pantalla.regresion = estado
        log = SALIDA / f"{n}.log"
        huella, huella_total = calcular_huella()
        guardada = leer_huella_guardada()
        if not a.forzar_regresion and guardada and guardada["huella"] == huella_total:
            seg = estado.transcurrido()
            motivo = (f"nada de lo que lee la cadena cambió desde la regresión limpia del "
                      f"{guardada.get('fecha', '?')} (commit {guardada.get('commit', '?')})")
            log.write_text(f"SALTEADA: {motivo}.\nHuella {huella_total} sobre "
                           f"{len(huella['archivos'])} archivos y {huella['entorno']}.\n"
                           f"Para correrla igual: --forzar-regresion\n", encoding="utf-8")
            resultados[n] = ("SALTEADA", seg)
            saltada = motivo
            pantalla.regresion = None
            pantalla.renglon(f"  [{k}/{total}] {'SALTEADA':10} {n:15} {seg:6.1f} s  {motivo}")
            return
        por_que = (["--forzar-regresion"] if a.forzar_regresion and guardada
                   and guardada["huella"] == huella_total else diferencias(huella, guardada))
        encabezado = (f"Corre porque: {'; '.join(por_que[:10])}"
                      f"{f' (y {len(por_que) - 10} más)' if len(por_que) > 10 else ''}\n")
        estado.detalle = ""
        rc, lineas = _correr(cmd, log, env, estado, encabezado)
        seg = estado.transcurrido()
        resultados[n] = ("PASS" if rc == 0 else f"FAIL ({rc})", seg)
        colas[n] = lineas
        pantalla.regresion = None
        pantalla.renglon(f"  [{k}/{total}] {resultados[n][0]:10} {n:15} {seg:6.1f} s  {d}\n"
                         f"      {lineas[0].rstrip()}")
        if rc == 0:
            tiempos["regresion_pasos"] = estado.pasos
            # Se guarda solo si nada cambió mientras corría: la huella tiene que describir
            # exactamente lo que la regresión acaba de comprobar.
            if calcular_huella()[1] == huella_total:
                guardar_huella(huella, huella_total)
            else:
                pantalla.renglon("      Algo de lo que lee la cadena cambió mientras corría: no se guarda la huella.")

    for i, (n, d, cmd) in enumerate(corren):
        pendientes = [previos.get(m) for m, _, _ in corren[i + 1:]]
        pantalla.falta_pendientes = None if None in pendientes else sum(pendientes)
        if n == "regresion":
            regresion()
            continue
        k = numero[n]
        estado = Estado(n, k, previos.get(n))
        pantalla.rapido = estado
        rc, lineas = _correr(cmd, SALIDA / f"{n}.log", env)
        seg = estado.transcurrido()
        resultados[n] = ("PASS" if rc == 0 else f"FAIL ({rc})", seg)
        colas[n] = lineas
        pantalla.rapido = None
        pantalla.renglon(f"  [{k}/{total}] {resultados[n][0]:10} {n:15} {seg:6.1f} s  {d}")
    pantalla.terminar()

    for n, (estado, seg) in resultados.items():
        if estado == "PASS":
            previos[n] = round(seg, 1)
    guardar_tiempos(tiempos)

    filas = [(n, *resultados[n]) if n in resultados else (n, "NO CORRIDO", 0.0) for n, _, _ in todos]
    fallan = [n for n, e, _ in filas if e.startswith("FAIL")]
    for n in fallan:
        cola = "".join(colas.get(n, [])).rstrip().splitlines()[-15:]
        print(f"\n  {n}, últimos renglones:")
        print("\n".join(f"      | {l}" for l in cola))
    no_corridos = [n for n, e, _ in filas if e == "NO CORRIDO"]
    print()
    if no_corridos:
        print(f"No corridos: {', '.join(no_corridos)}")
    print(f"Tardó {_segundos(time.monotonic() - pantalla.t0)}.")
    if fallan:
        print(f"[FAIL] {len(fallan)} candado(s): {', '.join(fallan)}. Lo que imprimió cada uno está en {SALIDA.relative_to(RAIZ).as_posix()}/<nombre>.log")
        if saltada:
            print(f"La regresión se salteó: {saltada}.")
        return 1
    corridos = len(filas) - len(no_corridos) - (1 if saltada else 0)
    print(f"[PASS] {corridos} candado(s) corridos, todos en PASS.")
    if saltada:
        print(f"La regresión se salteó: {saltada}. Para correrla igual: --forzar-regresion")
    return 0


if __name__ == "__main__":
    sys.exit(main())
