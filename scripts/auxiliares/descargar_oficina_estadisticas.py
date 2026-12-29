"""descargar_oficina_estadisticas.py — los tableros de la Oficina de Estadísticas de la CSJN, a CSV

La Corte publica sus informes estadísticos en PDF y como tableros de Tableau Public
(https://www.csjn.gov.ar/transparencia/datos-estadisticos). El tablero manda al navegador los números de
cada gráfico. Este script hace los mismos pedidos que hace la página, guarda cada respuesta tal cual llega
y arma con ellas un CSV por gráfico.

Uso, desde la raíz del repo (para bajar hace falta `pip install requests`; para armar, nada):
  python scripts/auxiliares/descargar_oficina_estadisticas.py               baja lo que falta y arma los CSV
  python scripts/auxiliares/descargar_oficina_estadisticas.py --solo-bajar  solo las respuestas crudas
  python scripts/auxiliares/descargar_oficina_estadisticas.py --solo-armar  solo los CSV, sin red
  ... --solo-armar --informe NOMBRE --comparar-con CARPETA   además compara, fila por fila, los CSV de ese
                                                             informe con otros del mismo nombre
Opciones: --informe NOMBRE (uno solo) · --crudo DIR · --salida DIR · --pausa SEG (default 2).

Qué se guarda:
  scripts/diagnostico/oficina_estadisticas/<informe>/<publicación>_r<revisión>/   lo crudo; git lo ignora
      _ficha.json, _sesion.json, _inicial.txt, NN_<id>_<pantalla>.json, _completo.json
  output/externos/oficina_estadisticas/informes.csv                  una fila por informe
  output/externos/oficina_estadisticas/<informe>/_indice.csv         una fila por gráfico
  output/externos/oficina_estadisticas/<informe>/<pantalla>__<hoja>.csv

Retoma solo: un tablero que ya se bajó entero y que la Oficina no volvió a publicar no se pide de nuevo. Si
lo volvió a publicar, la versión nueva va a otra carpeta y la anterior queda. Un corte pierde a lo sumo el
tablero en curso, porque la sesión de Tableau no se puede retomar.

Los CSV: el nombre y las columnas son los de la bajada de mayo de 2026 (H083), hecha con TableauScraper.
`<campo>-value` es el valor y `<campo>-alias` lo que muestra el gráfico; si el campo se repite, el segundo
lleva su nombre interno. Dos diferencias con mayo. Un gráfico de dos paneles sale entero, con la columna
`panel` adelante (antes salía solo el primero de cada campo). Lo que el panel no trae queda vacío (antes se
rellenaba con 0). No se saca, renombra ni limpia ningún campo.

Un gráfico con muchos puntos (las duraciones, el mapa de 2025) lo dibuja Tableau en su servidor y manda solo
la imagen. Queda en el índice con estado `imagen` y sin CSV.

Cuándo frena: si el sitio rechaza un pedido o pide un captcha, que no se intenta saltear, y si una respuesta
no tiene la forma esperada. Los pedidos de Tableau no están documentados y pueden cambiar.
"""
__version__ = "0.1"  # H294 (29/12/2026): primera versión. Reemplaza a estadisticas/export_tableau_playwright.py (H083), que dejó de andar.

import argparse, csv, json, re, sys, time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import unquote

RAIZ = Path(__file__).resolve().parents[2]
CRUDO = RAIZ / "scripts" / "diagnostico" / "oficina_estadisticas"
SALIDA = RAIZ / "output" / "externos" / "oficina_estadisticas"
HOST = "https://public.tableau.com"
ENCABEZADO = "global-session-header"   # viene al abrir la sesión; sin él, los pedidos siguientes dan 410
HORA_ARG = timezone(timedelta(hours=-3))

# carpeta, título, libro y vista de Tableau (perfil estad.sticas.csjn.corte.suprema). Un libro puede publicar
# más de una pestaña: los dos semestrales traen ingresos y resueltos, y cada pestaña es una vista.
INFORMES = [
    ("anuario_2025_casos_resueltos", "Anuario Estadístico. Casos resueltos 2025", "CasosResueltos2025final", "Resueltos"),
    ("anuario_2025_casos_ingresados", "Anuario Estadístico. Casos ingresados 2025", "Ingresos2025", "INGRESOS"),
    ("anuario_2024_casos_resueltos", "Anuario Estadístico 2024. Casos resueltos", "Resueltos2024", "Resueltos"),
    ("anuario_2024_casos_ingresados", "Anuario Estadístico 2024. Casos ingresados", "CasosIngresadosCSJN2024", "INGRESOS"),
    ("informe_semestre_1_2025_casos_ingresados", "Informe 1er Semestre 2025. Ingresos", "INFORME1er_SEMESTRE2025", "INGRESOS"),
    ("informe_semestre_1_2025_casos_resueltos", "Informe 1er Semestre 2025. Resueltos", "INFORME1er_SEMESTRE2025", "Resueltos1erSemestre2025"),
    ("informe_semestre_1_2026_casos_ingresados", "Informe 1er Semestre 2026. Ingresos", "1er_Semestre2026", "INGRESOS"),
    ("informe_semestre_1_2026_casos_resueltos", "Informe 1er Semestre 2026. Resueltos", "1er_Semestre2026", "RESUELTOS"),
    ("informe_tematico_iwecs", "Informe temático IWECS", "InformeIWECS", "InformeIWECS"),
]
COLS_INFORMES = ["informe", "titulo", "url", "fecha_publicacion", "revision", "fecha_bajada",
                 "pantallas", "tablas", "graficos_sin_datos"]
COLS_INDICE = ["orden", "id_pantalla", "pantalla", "hoja", "estado", "archivo", "filas", "columnas",
               "paneles", "nombres_columnas"]


class Frenado(Exception):
    """El sitio rechazó un pedido o contestó algo que no tiene la forma esperada."""


# ── lectura de las respuestas ────────────────────────────────────────────────

def buscar(nodo, clave):
    """Todos los valores guardados bajo `clave`, a cualquier profundidad."""
    pendientes = [nodo]
    while pendientes:
        n = pendientes.pop()
        if isinstance(n, dict):
            if clave in n:
                yield n[clave]
            pendientes.extend(n.values())
        elif isinstance(n, list):
            pendientes.extend(n)


def partir_bloques(texto):
    """La respuesta inicial es '<largo>;{json}<largo>;{json}'. Devuelve los JSON."""
    bloques, pos, lector, texto = [], 0, json.JSONDecoder(), texto.rstrip()
    while pos < len(texto):
        bloque, pos = lector.raw_decode(texto, texto.index(";", pos) + 1)
        bloques.append(bloque)
    return bloques


def nombre_archivo(texto):
    """El mismo recorte de nombres que la bajada de mayo."""
    return re.sub(r"[^\w\-]+", "_", str(texto).strip()).strip("_")[:80] or "sin_nombre"


def en_una_linea(texto):
    return " ".join(str(texto).split())


def pantalla_activa(respuesta):
    """(id de la pantalla, sus zonas, la respuesta útil). Frena si el comando no la cambió."""
    apm = respuesta["vqlCmdResponse"]["layoutStatus"].get("applicationPresModel") or {}
    flip = next(buscar(apm, "flipboard"), None)
    if not flip:
        error = next(buscar(respuesta, "errorMessage"), "la respuesta no trae la pantalla")
        raise Frenado(en_una_linea(error))
    activa = flip["activeStoryPointId"]
    return activa, flip["storyPoints"][str(activa)]["dashboardPresModel"]["zones"], apm


def diccionario(apm):
    """Los valores de la pantalla, por tipo de dato. Los gráficos guardan posiciones en estas listas."""
    dicc = {}
    segmentos = (apm.get("dataDictionary") or {}).get("dataSegments") or {}
    for clave in sorted(segmentos, key=int):
        for col in (segmentos[clave] or {}).get("dataColumns", []):
            dicc.setdefault(col["dataType"], []).extend(col["dataValues"])
    return dicc


def leer_tabla(datos, dicc):
    """(columnas, filas, paneles) de un gráfico. Una fila es una marca del gráfico; un panel es cada uno
    de los gráficos superpuestos que comparten hoja."""
    textos = dicc.get("cstring", [])
    columnas, por_panel = [], {}
    for col in datos["vizDataColumns"]:
        if not col.get("fieldCaption"):
            continue                      # el identificador interno de la marca, lo único sin nombre
        valores = dicc.get(col.get("dataType"), textos)
        partes = [(p, datos["paneColumnsList"][p]["vizPaneColumns"][c])
                  for p, c in zip(col["paneIndices"], col["columnIndices"])]
        for indices, sufijo in (("valueIndices", "value"), ("aliasIndices", "alias")):
            if not any(parte.get(indices) for _, parte in partes):
                continue
            nombre = f"{col['fieldCaption']}-{sufijo}"
            if nombre in columnas:
                nombre = f"{col['fieldCaption']}-{col['fn']}-{sufijo}"
            if nombre in columnas:
                raise Frenado(f"dos columnas con el mismo nombre: {nombre}")
            columnas.append(nombre)
            for p, parte in partes:
                if parte.get(indices):
                    por_panel.setdefault(p, {})[nombre] = [
                        valores[i] if i >= 0 else textos[-i - 1] for i in parte[indices]]
    filas = []
    for p in sorted(por_panel):
        largos = {len(v) for v in por_panel[p].values()}
        if len(largos) != 1:
            raise Frenado(f"el panel {p + 1} trae columnas de distinto largo: {sorted(largos)}")
        for i in range(largos.pop()):
            fila = {n: v[i] for n, v in por_panel[p].items()}
            filas.append({"panel": p + 1, **fila})
    if len(por_panel) > 1:
        columnas.insert(0, "panel")
    return columnas, filas, len(por_panel)


def leer_pantalla(respuesta):
    """[(hoja, estado, columnas, filas, paneles)] de una pantalla, en el orden del tablero."""
    _, zonas, apm = pantalla_activa(respuesta)
    dicc, salida = diccionario(apm), []
    for zona in zonas.values():
        visual = (zona.get("presModelHolder") or {}).get("visual")
        if visual is None:
            continue                      # títulos, textos, filtros e imágenes sueltas
        datos = (visual.get("vizData") or {}).get("paneColumnsData")
        if datos:
            salida.append((zona["worksheet"], "datos", *leer_tabla(datos, dicc)))
        elif apm.get("renderMode") == "render-mode-server":
            salida.append((zona["worksheet"], "imagen", [], [], 0))
        else:
            raise Frenado(f"el gráfico {zona.get('worksheet')!r} vino sin datos")
    return salida


# ── bajada ───────────────────────────────────────────────────────────────────

def pestanas_sin_bajar(bloques, libro):
    """Las pestañas que el libro publica y que no están en INFORMES."""
    solo_letras = lambda t: re.sub(r"\W", "", t)  # noqa: E731
    vistas = {solo_letras(v) for _, _, l, v in INFORMES if l == libro}
    return [h["sheet"] for h in next(buscar(bloques, "sheetsInfo"), [])
            if h.get("isPublished") and solo_letras(h["sheet"]) not in vistas]


def guardar(r, destino):
    """Guarda la respuesta tal cual vino. Frena ante un rechazo o un captcha."""
    accion = r.headers.get("x-amzn-waf-action")
    if accion or r.status_code != 200:
        raise Frenado(f"el sitio contestó {r.status_code}"
                      f"{f' y pidió {accion}' if accion else ''}. Empieza con {r.text[:150]!r}")
    destino.write_bytes(r.content)
    return r


def carpeta_de_version(base, ficha):
    dia = datetime.fromtimestamp(ficha["lastPublishDate"] / 1000, HORA_ARG)
    return base / f"{dia:%Y-%m-%d}_r{ficha['revision']}"


def bajar(informe, libro, vista, crudo, pausa):
    import requests
    s = requests.Session()
    s.headers["Accept-Language"] = "es-AR,es;q=0.9"
    base = crudo / informe
    base.mkdir(parents=True, exist_ok=True)

    provisoria = base / "_ficha.part"
    ficha = guardar(s.get(f"{HOST}/profile/api/single_workbook/{libro}?", timeout=60), provisoria).json()
    carpeta = carpeta_de_version(base, ficha)
    carpeta.mkdir(exist_ok=True)
    if (carpeta / "_completo.json").exists():
        provisoria.unlink()
        print(f"    ya está bajado y no se volvió a publicar ({carpeta.name})")
        return
    provisoria.replace(carpeta / "_ficha.json")
    time.sleep(pausa)

    r = guardar(s.post(f"{HOST}/vizql/w/{libro}/v/{vista}/startSession/viewing"
                       "?:embed=y&:showVizHome=no&:redirect=auth&:language=es-ES", timeout=60),
                carpeta / "_sesion.json")
    config = r.json()
    if ENCABEZADO in r.headers:
        s.headers[ENCABEZADO] = r.headers[ENCABEZADO]
    raiz, sesion = HOST + config["vizql_root"], config["sessionid"]
    time.sleep(pausa)

    # Los mismos campos que manda la página. El idioma hace que los totales digan "Todo" y no "All".
    r = guardar(s.post(f"{raiz}/bootstrapSession/sessions/{sesion}", timeout=120, data={
        "sheet_id": config["sheetId"], "clientDimension": json.dumps({"w": 1920, "h": 1080}),
        "renderMapsClientSide": "true", "isBrowserRendering": "true",
        "browserRenderingThreshold": str(config.get("browser_rendering_threshold", 100)),
        "formatDataValueLocally": "false", "devicePixelRatio": "1", "clientRenderPixelLimit": "25000000",
        "locale": "es_ES", "language": "es"}), carpeta / "_inicial.txt")
    bloques = partir_bloques(r.content.decode("utf-8"))
    pantallas = next(buscar(bloques, "storypointNavItems"), None)
    if not pantallas:
        raise Frenado("el tablero no es una historia: no trae la lista de pantallas")
    for hoja in pestanas_sin_bajar(bloques, libro):
        print(f"    AVISO: el libro publica también la pestaña {hoja!r}, que este script no baja")
    orden = list(enumerate(pantallas, 1))
    # La pantalla en la que abre el tablero va al final: si se la pide estando en ella, vuelve sin datos.
    abre_en = next(buscar(bloques, "flipboard"))["activeStoryPointId"]
    orden.sort(key=lambda x: x[1]["storyPointId"] == abre_en)

    for hechas, (n, p) in enumerate(orden, 1):
        time.sleep(pausa)
        titulo = en_una_linea(p["storyPointCaption"])
        campos = {"storyboard": unquote(config["sheetId"]), "storyPointId": str(p["storyPointId"]),
                  "shouldAutoCapture": "false", "shouldAutoRevert": "true"}
        r = guardar(s.post(f"{raiz}/sessions/{sesion}/commands/tabdoc/set-active-story-point",
                           files={k: (None, v) for k, v in campos.items()}, timeout=120),
                    carpeta / f"{n:02d}_{p['storyPointId']}_{nombre_archivo(titulo)}.json")
        respuesta = json.loads(r.content)
        if pantalla_activa(respuesta)[0] != p["storyPointId"]:
            raise Frenado(f"se pidió la pantalla {titulo!r} y vino otra")
        hojas = Counter(h[1] for h in leer_pantalla(respuesta))
        print(f"    {100 * hechas // len(orden):>3} %  pantalla {hechas} de {len(orden)}  {titulo}  "
              f"({hojas['datos']} tablas{', ' + str(hojas['imagen']) + ' solo imagen' if hojas['imagen'] else ''})",
              flush=True)

    (carpeta / "_completo.json").write_text(json.dumps({
        "bajado": datetime.now(HORA_ARG).isoformat(timespec="seconds"), "version_script": __version__,
        "pantallas": [{"orden": n, "id": p["storyPointId"], "titulo": en_una_linea(p["storyPointCaption"])}
                      for n, p in enumerate(pantallas, 1)]}, ensure_ascii=False, indent=1), encoding="utf-8")


# ── armado ───────────────────────────────────────────────────────────────────

def escribir_csv(ruta, columnas, filas):
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, columnas, restval="", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(filas)


def ultima_version(base):
    """La última publicación bajada entera."""
    listas = [p.parent for p in base.glob("*/_completo.json")]
    fecha = lambda c: json.loads((c / "_ficha.json").read_text(encoding="utf-8"))["lastPublishDate"]  # noqa: E731
    return max(listas, key=fecha, default=None)


def armar(informe, titulo, libro, vista, crudo, salida):
    """Escribe los CSV y el índice de un informe. Devuelve su fila de informes.csv."""
    carpeta = ultima_version(crudo / informe)
    if carpeta is None:
        raise Frenado("no hay ninguna versión bajada entera")
    ficha = json.loads((carpeta / "_ficha.json").read_text(encoding="utf-8"))
    hecho = json.loads((carpeta / "_completo.json").read_text(encoding="utf-8"))
    tablas, indice = {}, []
    for p in hecho["pantallas"]:
        [ruta] = carpeta.glob(f"{p['orden']:02d}_{p['id']}_*.json")
        try:
            hojas = leer_pantalla(json.loads(ruta.read_text(encoding="utf-8")))
        except Frenado as e:
            raise Frenado(f"pantalla {p['titulo']!r}: {e}")
        comun = {"orden": p["orden"], "id_pantalla": p["id"], "pantalla": p["titulo"]}
        if not hojas:
            indice.append({**comun, "estado": "sin_graficos"})
        for hoja, estado, columnas, filas, paneles in hojas:
            fila = {**comun, "hoja": hoja, "estado": estado}
            if estado == "datos":
                archivo = f"{nombre_archivo(p['titulo'])}__{nombre_archivo(hoja)}.csv"
                if archivo in tablas:
                    raise Frenado(f"dos gráficos con el mismo nombre de archivo: {archivo}")
                tablas[archivo] = (columnas, filas)
                fila.update(archivo=archivo, filas=len(filas), columnas=len(columnas), paneles=paneles,
                            nombres_columnas=" | ".join(columnas))
            indice.append(fila)

    destino = salida / informe
    destino.mkdir(parents=True, exist_ok=True)
    for archivo, (columnas, filas) in tablas.items():
        escribir_csv(destino / archivo, columnas, filas)
    escribir_csv(destino / "_indice.csv", COLS_INDICE, indice)
    for vieja in sorted({p.name for p in destino.glob("*.csv")} - set(tablas) - {"_indice.csv"}):
        print(f"    AVISO: {vieja} está en la carpeta y no en esta versión del tablero")
    sin_datos = sum(f["estado"] == "imagen" for f in indice)
    print(f"    {len(tablas)} tablas, {sin_datos} gráficos que vienen solo como imagen ({carpeta.name})")
    return {"informe": informe, "titulo": titulo, "url": f"{HOST}/views/{libro}/{vista}",
            "fecha_publicacion": carpeta.name[:10], "revision": ficha["revision"],
            "fecha_bajada": hecho["bajado"][:10], "pantallas": len(hecho["pantallas"]),
            "tablas": len(tablas), "graficos_sin_datos": sin_datos}


def comparar(nueva, vieja):
    """Compara los CSV del mismo nombre de dos carpetas, fila por fila y sin mirar el orden de las filas."""
    def leer(ruta):
        with ruta.open(encoding="utf-8-sig", newline="") as f:
            lector = csv.DictReader(f)
            return list(lector.fieldnames or []), list(lector)

    nombres = lambda d: {p.name for p in d.glob("*.csv") if not p.name.startswith("_")}  # noqa: E731
    a, b = nombres(nueva), nombres(vieja)
    iguales = 0
    for n in sorted(a & b):
        (ca, fa), (cb, fb) = leer(nueva / n), leer(vieja / n)
        comunes = [c for c in cb if c in ca]
        cuenta = lambda filas: Counter(tuple(f[c] for c in comunes) for f in filas)  # noqa: E731
        ka, kb = cuenta(fa), cuenta(fb)
        notas = [f"columna nueva: {c}" for c in ca if c not in cb] + [f"columna que falta: {c}" for c in cb if c not in ca]
        if ka != kb:
            notas.append(f"filas: {(ka & kb).total()} iguales, {(ka - kb).total()} solo en la nueva, "
                         f"{(kb - ka).total()} solo en la vieja")
        iguales += not notas
        if notas:
            print(f"      {n}\n        " + "\n        ".join(notas))
    print(f"    comparación con {vieja}: {iguales} tablas iguales de {len(a & b)}; "
          f"solo en la nueva {sorted(a - b) or 'ninguna'}; solo en la vieja {sorted(b - a) or 'ninguna'}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Los tableros de la Oficina de Estadísticas de la CSJN, a CSV")
    modo = ap.add_mutually_exclusive_group()
    modo.add_argument("--solo-bajar", action="store_true")
    modo.add_argument("--solo-armar", action="store_true")
    ap.add_argument("--informe", choices=[i[0] for i in INFORMES])
    ap.add_argument("--crudo", type=Path, default=CRUDO)
    ap.add_argument("--salida", type=Path, default=SALIDA)
    ap.add_argument("--comparar-con", type=Path)
    ap.add_argument("--pausa", type=float, default=2)
    a = ap.parse_args()
    if a.comparar_con and (not a.informe or a.solo_bajar):
        ap.error("--comparar-con va con --informe y no va con --solo-bajar")
    elegidos = [i for i in INFORMES if a.informe in (None, i[0])]

    for tarea in ("bajar", "armar"):
        if (tarea == "bajar" and a.solo_armar) or (tarea == "armar" and a.solo_bajar):
            continue
        filas = []
        for n, (informe, titulo, libro, vista) in enumerate(elegidos, 1):
            print(f"\n[{tarea}] informe {n} de {len(elegidos)}: {titulo}", flush=True)
            try:
                if tarea == "bajar":
                    bajar(informe, libro, vista, a.crudo, a.pausa)
                else:
                    filas.append(armar(informe, titulo, libro, vista, a.crudo, a.salida))
            except (Frenado, OSError, LookupError, ValueError) as e:   # requests hereda de OSError
                sys.exit(f"\nSE CORTÓ en {informe}. {type(e).__name__}: {e}\nLo terminado hasta acá quedó guardado.")
            if tarea == "armar" and a.comparar_con:
                comparar(a.salida / informe, a.comparar_con)
        if tarea == "armar" and not a.informe:
            escribir_csv(a.salida / "informes.csv", COLS_INFORMES, filas)
    print("\nTERMINÓ.")


if __name__ == "__main__":
    main()
