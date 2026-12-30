"""test_estadisticas.py — H305. Los gráficos de las estadísticas oficiales cierran con los totales de cada informe.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_estadisticas.py
"""
import csv
import sys
from pathlib import Path

import pytest

pd = pytest.importorskip("pandas")
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "consulta"))
import estadisticas as es  # noqa: E402
import vista_estadisticas as ve  # noqa: E402


def abrir(ruta):
    return RAIZ / ruta


SERIES = es.series(abrir)


def leer_csv(ruta):
    with abrir(ruta).open(encoding="utf-8-sig", newline="") as h:
        return list(csv.DictReader(h))


def test_cada_grafico_suma_el_total_oficial():
    esperado = {}
    for g in leer_csv(f"{es.META}/graficos.csv"):
        if g["total"]:
            k = g["grafico"], g["serie"], g["periodo"]
            esperado[k] = esperado.get(k, 0) + int(g["total"])
    suma = SERIES[SERIES["grafico"] != "anual"].groupby(["grafico", "serie", "periodo"])["casos"].sum().to_dict()
    assert suma == esperado


def test_los_totales_que_dice_el_leeme():
    resueltos = SERIES[(SERIES["serie"] == "Resueltos") & (SERIES["periodo"] == "2024")]
    assert resueltos.groupby("grafico")["casos"].sum().to_dict() == {"secretaria": 19056, "via": 19056}
    fallos = leer_csv(f"{es.CARPETA}/anuario_2024_casos_resueltos/Casos_con_Fallos_dictados__Hoja_59.csv")
    assert list(fallos[0].values()) == ["12521"]


def test_la_serie_anual_coincide_con_los_graficos_de_2024_y_2025():
    anual = SERIES[SERIES["grafico"] == "anual"].set_index(["serie", "nombre"])["casos"]
    secretarias = SERIES[SERIES["grafico"] == "secretaria"].groupby(["serie", "periodo"])["casos"].sum()
    for serie in ("Ingresados", "Resueltos"):
        for anio in ("2024", "2025"):
            assert anual[serie, anio] == secretarias[serie, anio]


def test_todas_las_categorias_tienen_su_nombre_claro():
    claros = {(f["grafico"], f["nombre"]) for f in leer_csv(f"{es.META}/nombres.csv")}
    usados = {(g, n) for g, n in zip(SERIES["grafico"], SERIES["nombre"]) if g != "anual"}
    assert usados == claros


def test_las_proporciones_dan_casos_enteros():
    """En las tablas que traen solo la proporción, multiplicarla por el total da un número entero."""
    for g in leer_csv(f"{es.META}/graficos.csv"):
        if g["unidad"] == es.EN_PARTES:
            for f in leer_csv(f"{es.CARPETA}/{g['informe']}/{g['archivo']}"):
                casos = float(f[g["valor"]]) * int(g["total"])
                assert abs(casos - round(casos)) < 1e-6


def test_el_indice_trae_todos_los_graficos():
    i = es.indice(abrir)
    assert ((i["ruta"] != "").sum(), (i["ruta"] == "").sum()) == (220, 10)
    assert all(abrir(r).exists() for r in i["ruta"] if r)
    assert not i.duplicated(["Informe", "Pantalla", "Gráfico"]).any()   # con ese rótulo se elige cuál abrir


def test_juntar_no_pierde_casos():
    t = ve.comparar(SERIES, "via", ["2024", "2025"])
    juntas = ve.juntar(t, 0.01)
    assert juntas["casos"].sum() == t["casos"].sum()
    assert any(n.startswith("Las otras") for n in juntas["nombre"])
