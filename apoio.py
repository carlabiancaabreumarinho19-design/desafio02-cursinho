"""Gráficos e cálculo do teste t de Welch usados no notebook."""

import numpy as np
import pypdfium2 as pdfium
from reportlab.graphics import renderPDF
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.charts.lineplots import LinePlot
from reportlab.graphics.shapes import Drawing, String
from reportlab.graphics.widgets.markers import makeMarker
from reportlab.lib.colors import Color, HexColor


def _figura(grafico, eixo_nota, titulo, rotulo_x, rotulo_y):
    desenho = Drawing(500, 275)
    grafico.x, grafico.y = 56, 45
    grafico.width, grafico.height = 415, 165
    eixo_nota.valueMin, eixo_nota.valueMax, eixo_nota.valueStep = 0, 100, 20
    eixo_nota.visibleGrid = True
    eixo_nota.gridStrokeColor = HexColor("#d6dfe1")
    eixo_nota.gridStrokeWidth = 0.4
    desenho.add(grafico)
    desenho.add(String(56, 251, titulo, fontName="Helvetica-Bold", fontSize=15))
    desenho.add(String(56, 226, rotulo_y, fontSize=10))
    desenho.add(String(263, 10, rotulo_x, textAnchor="middle", fontSize=10))
    with pdfium.PdfDocument(renderPDF.drawToString(desenho)) as pdf:
        return pdf[0].render(scale=2).to_pil().convert("RGB")


def grafico_turnos(medias):
    grafico = VerticalBarChart()
    grafico.categoryAxis.categoryNames = list(medias.index)
    grafico.data = [medias.tolist()]
    grafico.bars[0].fillColor = HexColor("#246b78")
    grafico.bars[0].strokeColor = None
    grafico.barLabelFormat = lambda valor: f"{valor:.2f}".replace(".", ",")
    grafico.barLabels.nudge = 6
    grafico.barLabels.fontSize = 11
    return _figura(grafico, grafico.valueAxis, "Nota média por turno",
                   "Turno das aulas", "Nota média (pontos)")


def grafico_estudo(horas, notas):
    grafico = LinePlot()
    grafico.joinedLines = False
    grafico.lineLabelFormat = None
    grafico.data = [list(zip(horas, notas))]
    grafico.xValueAxis.valueMin = 0
    grafico.xValueAxis.valueStep = 2
    grafico.xValueAxis.valueMax = max(2, 2 * np.ceil(horas.max() / 2))
    ponto = makeMarker("FilledCircle")
    ponto.size = 4
    ponto.fillColor = Color(0.09, 0.46, 0.51, alpha=0.66)
    ponto.strokeColor = None
    grafico.lines[0].symbol = ponto
    return _figura(grafico, grafico.yValueAxis, "Horas de estudo e nota final",
                   "Horas de estudo por semana fora da aula", "Nota no simulado final (pontos)")


def teste_welch(grupo_a, grupo_b):
    """Retorna a estatística t, os graus de liberdade de Welch e o p bilateral."""
    va = grupo_a.var(ddof=1) / len(grupo_a)
    vb = grupo_b.var(ddof=1) / len(grupo_b)
    t = (grupo_a.mean() - grupo_b.mean()) / np.sqrt(va + vb)
    gl = (va + vb) ** 2 / (va ** 2 / (len(grupo_a) - 1) + vb ** 2 / (len(grupo_b) - 1))

    # A soma das duas caudas da distribuição t equivale à razão entre as
    # áreas de |t| até infinito e de zero até infinito, por simetria.
    nos, pesos = np.polynomial.legendre.leggauss(96)
    u = (nos + 1) / 2

    def area_da_cauda(inicio):
        x = inicio + u / (1 - u)  # transforma (0, 1) em (inicio, infinito)
        densidade = (1 + x ** 2 / gl) ** (-(gl + 1) / 2)
        return np.sum(pesos * densidade / (2 * (1 - u) ** 2))

    return t, gl, area_da_cauda(abs(t)) / area_da_cauda(0)
