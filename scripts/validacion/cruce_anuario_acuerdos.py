#!/usr/bin/env python3
"""cruce_anuario_acuerdos.py — los totales de los acuerdos de sjconsulta contra los que publica la Corte (H309)

Compara la tabla de acuerdos (output/externos/csjn_sjconsulta_acuerdos_fallos.csv, un fallo por fila) con los informes
de casos resueltos de la Oficina de Estadísticas (output/externos/oficina_estadisticas/): los anuarios 2024 y 2025 y los
primeros semestres de 2025 y 2026. Responde si la tabla de acuerdos tiene todos
los fallos que cuenta la Corte.

Escribe output/validacion/cruce_anuario_acuerdos.csv, una fila por período y medida:
  periodo, medida, unidad
  acuerdos, estadistica    las dos cantidades
  diferencia               acuerdos menos estadistica
  diferencia_pct           la diferencia sobre la estadística, en porcentaje con dos decimales
  archivo                  de qué archivo de la Oficina sale

Medidas:
  acuerdos              fechas en que la Corte firmó fallos
  fallos                fallos distintos. Un fallo puede resolver varios expedientes.
  decisiones            expedientes resueltos, contados una vez por cada fallo que los decide. En los acuerdos es uno por
                        fallo más `hijos`, que son los otros expedientes del mismo fallo.
  casos                 lo mismo contra los expedientes distintos de la Oficina. Los acuerdos no traen el número de los
                        `hijos`, así que el que tuvo dos fallos en el período se cuenta dos veces.
  inadmisibles          expedientes con `inadmisible_competencia` que empieza con "Inadmisible"
  previsionales         expedientes con `materia_secretaria` Previsional, contra los de la Secretaría Judicial Nº 2
  inconstitucionalidad  expedientes con la marca `inconstitucional`

Lo que el cruce no dice. La Oficina publica totales y no fallos, así que no se puede calcular un κ ni saber si coinciden
los mismos fallos. Sus rótulos hacen pensar que sale de la misma base que sjconsulta. Entonces la coincidencia dice
que la descarga no perdió fallos, y no dice que la Secretaría clasificó bien ni que la lista tenga todo lo que se firmó.
De los fallos firmados fuera del calendario, 347:614, 347:1673 y 348:443 no están en los acuerdos y tampoco parecen
estar en la cuenta de la Oficina, que en esas tres semanas da el mismo número que los acuerdos. La Oficina cuenta inadmisibles y
previsionales solo entre las decisiones que cierran el caso, y los acuerdos no separan las de trámite.

Uso, desde la raíz del repo:
  python scripts/validacion/cruce_anuario_acuerdos.py [--salida CSV]
"""
__version__ = "0.1"  # H309: primera versión
import argparse, csv, sys
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

RAIZ = Path(__file__).resolve().parents[2]
ACUERDOS = RAIZ / "output" / "externos" / "csjn_sjconsulta_acuerdos_fallos.csv"
OFICINA = RAIZ / "output" / "externos" / "oficina_estadisticas"
SALIDA = RAIZ / "output" / "validacion" / "cruce_anuario_acuerdos.csv"
COLUMNAS = ["periodo", "medida", "unidad", "acuerdos", "estadistica", "diferencia", "diferencia_pct", "archivo"]

# período -> desde, hasta (fecha_iso, los dos inclusive)
PERIODOS = {"2024": ("2024-01-01", "2024-12-31"), "2025": ("2025-01-01", "2025-12-31"),
            "2025-S1": ("2025-01-01", "2025-06-30"), "2026-S1": ("2026-01-01", "2026-06-30")}

# medida -> unidad, qué fallos cuenta
MEDIDAS = {
    "acuerdos": ("fecha", lambda r: True),
    "fallos": ("fallo", lambda r: True),
    "decisiones": ("expediente", lambda r: True),
    "casos": ("expediente", lambda r: True),
    "inadmisibles": ("expediente", lambda r: r["inadmisible_competencia"].startswith("Inadmisible")),
    "previsionales": ("expediente", lambda r: r["materia_secretaria"] == "Previsional"),
    "inconstitucionalidad": ("expediente", lambda r: r["inconstitucional"] == "1"),
}

# De dónde sale cada número: archivo, columna y valores que identifican la fila. Los nombres cambian de un informe a
# otro. Una columna se nombra por cómo empieza. `sobre` es el total cuando la Oficina da solo la proporción.
A24, A25 = "anuario_2024_casos_resueltos", "anuario_2025_casos_resueltos"
S25, S26 = "informe_semestre_1_2025_casos_resueltos", "informe_semestre_1_2026_casos_resueltos"
REC = "REC("
FUENTES = {
    ("2024", "acuerdos"): (f"{A24}/Acuerdos_año_2024__Hoja_56.csv", REC, {}),
    ("2025", "acuerdos"): (f"{A25}/Acuerdos_año_2025__Hoja_56.csv", REC, {}),
    ("2025-S1", "acuerdos"): (f"{S25}/Acuerdos_1er_Sem_2025__Hoja_56.csv", REC, {}),
    ("2026-S1", "acuerdos"): (f"{S26}/Acuerdos_1er_Sem_2026__Hoja_56.csv", REC, {}),
    ("2024", "fallos"): (f"{A24}/Casos_con_Fallos_dictados__Hoja_59.csv", REC, {}),
    ("2024", "decisiones"): (f"{A24}/Casos_con_Fallos_dictados__fallos_causas_from_fallos_2.csv", REC,
                             {"Tipo decision-value": "%all%"}),
    ("2024", "casos"): (f"{A24}/Casos_con_Fallos_dictados__Hoja_59_2.csv", "RECDIST(", {}),
    ("2024", "inadmisibles"): (f"{A24}/Recursos_según_cumplimientos_de_requisitos__tipo_des_causas.csv", REC,
                               {"Requisitos Cumplidos/Incumplidos-value": "INADMISIBLES", "Tipo Caso-value": "%all%"}),
    ("2024", "previsionales"): (f"{A24}/Porcentajes_de_Casos_resueltos_por_Secretaría_de_radicación__casos_x_tipo_y_sec_2.csv",
                                REC, {"Secretaria-value": "Sec. Judicial Nº 2"}),
    ("2024", "inconstitucionalidad"): (f"{A24}/Inconstitucionalidades__incosnt_y_cuestion_fed_y_prece.csv", "SUMA(",
                                       {"Desc Tipo Recurso": "%all%", "Remisión-value": "%all%"}),
    ("2025", "fallos"): (f"{A25}/Casos_con_fallos_dictados__fallos_dictados_orig_2.csv", REC, {}),
    ("2025", "decisiones"): (f"{A25}/Casos_con_fallos_dictados__DECIS_HORIZ.csv", REC, {"Tipo Decisión-value": "%all%"}),
    ("2025", "casos"): (f"{A25}/Casos_con_fallos_dictados__casos_impactados_orig_2.csv", REC, {}),
    ("2025", "inadmisibles"): (f"{A25}/Recursos_según_cumplimiento_de_requisitos__tipo_des_causas.csv", REC,
                               {"DESC TIPO RECURSO": "%all%", "Admisibilidad-value": "INADMISIBLE"}),
    ("2025", "previsionales"): (f"{A25}/Porcentajes_de_Casos_resueltos_por_Secretaría_de_radicación__casos_x_tipo_y_sec_2.csv",
                                REC, {"panel": "1", "DESC SECRETARIA": "Sec. Judicial Nº 2"}),
    ("2025", "inconstitucionalidad"): (f"{A25}/Inconstitucionalidades__incosnt_y_cuestion_fed_y_prece.csv", REC,
                                       {"DESC TIPO RECURSO": "%all%", "Remisión-value": "%all%"}),
    ("2025-S1", "fallos"): (f"{S25}/Casos_con_Fallos_dictados__Hoja_59.csv", "RECDIST(", {}),
    ("2025-S1", "decisiones"): (f"{S25}/Casos_con_Fallos_dictados__decisiones.csv", REC, {"Tipo_decision-value": "%all%"}),
    ("2025-S1", "casos"): (f"{S25}/Casos_con_Fallos_dictados__casos_afectados.csv", REC, {}),
    ("2025-S1", "inadmisibles"): (f"{S25}/Recursos_por_habilitación_de_vía_de_acceso__tipo_des_causas.csv", REC,
                                  {"Via de Acceso-value": "%all%", "Inadmisibilidad (grupo)-value": "INADMISIBLES"}),
    ("2025-S1", "previsionales"): (f"{S25}/Casos_resueltos_por_Secretaría_de_radicación__casos_x_tipo_y_sec_2.csv", REC,
                                   {"DESC SECRETARIA": "Sec. Judicial Nº 2"},
                                   f"{S25}/Casos_con_Fallos_dictados__casos_resueltos.csv"),
    ("2025-S1", "inconstitucionalidad"): (f"{S25}/Inconstitucionalidades__incosnt_juri_y_norma.csv", REC,
                                          {"Tipo Norma-value": "%all%"}),
    ("2026-S1", "fallos"): (f"{S26}/Casos_con_Fallos_dictados__Hoja_59.csv", "RECDIST(", {}),
    ("2026-S1", "decisiones"): (f"{S26}/Casos_con_Fallos_dictados__decisiones.csv", REC, {"Tipodecisión-value": "%all%"}),
    ("2026-S1", "casos"): (f"{S26}/Casos_con_Fallos_dictados__casos_afectados.csv", REC, {}),
    ("2026-S1", "inadmisibles"): (f"{S26}/Recursos_por_habilitación_de_vía_de_acceso__tipo_des_causas.csv", REC,
                                  {"DESC TIPO RECURSO": "%all%", "Inadmisibilidad (grupo)-value": "INADMISIBLE"}),
    ("2026-S1", "previsionales"): (f"{S26}/Casos_resueltos_por_Secretaría_de_radicación__casos_x_tipo_y_sec_2.csv", REC,
                                   {"Desc Secretaria-value": "Sec. Judicial Nº 2"}),
    ("2026-S1", "inconstitucionalidad"): (f"{S26}/Inconstitucionalidades__incosnt_juri_y_norma_2.csv", "Valores de medidas",
                                          {"Nombres de medidas-alias": "CASOS"}),
}


def leer(ruta):
    with Path(ruta).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _columna(fila, empieza, ruta):
    c = next((k for k in fila if k.startswith(empieza)), None)
    if c is None: raise SystemExit(f"{ruta}: no hay una columna que empiece con {empieza}")
    return c


def de_la_oficina(oficina, archivo, columna, fila=None, sobre=None):
    """El número de una celda. Frena si la fila no aparece justo una vez, para no tomar otra en silencio."""
    t = leer(oficina / archivo)
    if not t: raise SystemExit(f"{archivo}: vacío")
    for c, v in (fila or {}).items():
        k = _columna(t[0], c, archivo); t = [r for r in t if r[k] == v]
        if not t: break
    if len(t) != 1: raise SystemExit(f"{archivo}: esperaba una fila con {fila or 'el total'} y hay {len(t)}")
    valor = t[0][_columna(t[0], columna, archivo)]
    if sobre: return round(float(valor) * de_la_oficina(oficina, sobre, REC))
    return int(valor.replace(".", ""))  # la Oficina escribe algunos miles con punto


def cruzar(acuerdos, oficina=OFICINA, fuentes=FUENTES):
    filas = []
    for periodo, (desde, hasta) in PERIODOS.items():
        del_periodo = [r for r in acuerdos if desde <= r["fecha_iso"] <= hasta]
        for medida, (unidad, cuenta) in MEDIDAS.items():
            if (periodo, medida) not in fuentes: continue
            elegidos = [r for r in del_periodo if cuenta(r)]
            n = {"fecha": lambda: len({r["fecha_iso"] for r in elegidos}), "fallo": lambda: len(elegidos),
                 "expediente": lambda: sum(1 + int(r["hijos"] or 0) for r in elegidos)}[unidad]()
            fuente = fuentes[periodo, medida]; e = de_la_oficina(oficina, *fuente)
            filas.append(dict(zip(COLUMNAS, [periodo, medida, unidad, n, e, n - e, f"{100 * (n - e) / e:.2f}", fuente[0]])))
    return filas


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--acuerdos", type=Path, default=ACUERDOS); p.add_argument("--oficina", type=Path, default=OFICINA)
    p.add_argument("--salida", type=Path, default=SALIDA)
    a = p.parse_args(argv)
    filas = cruzar(leer(a.acuerdos), a.oficina)
    with a.salida.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNAS, lineterminator="\n"); w.writeheader(); w.writerows(filas)
    print(f"{'período':<9}{'medida':<22}{'acuerdos':>9}{'oficina':>9}{'dif.':>7}{'%':>8}")
    for r in filas:
        print(f"{r['periodo']:<9}{r['medida']:<22}{r['acuerdos']:>9}{r['estadistica']:>9}{r['diferencia']:>7}{r['diferencia_pct']:>8}")
    print(f"Escrito {a.salida}")


if __name__ == "__main__":
    main()
