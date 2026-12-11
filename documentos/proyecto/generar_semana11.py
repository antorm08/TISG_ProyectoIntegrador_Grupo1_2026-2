#!/usr/bin/env python3
"""Genera el entregable S11 (arquitectura de datos y conocimiento): figuras
SVG/PDF/PNG, PDF y DOCX desde el mismo Markdown, y manifiesto con SHA-256.

Sigue el patrón de generar_semana7.py y reutiliza sus utilidades de dibujo y de
tokenización Markdown sin modificarlo. No sobrescribe una entrega ya publicada.
Elaboración asistida por IA; pendiente de validación humana.

Uso:  python -X utf8 -B documentos/proyecto/generar_semana11.py
"""

from html import escape
from pathlib import Path
from datetime import datetime, timezone
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "arquitectura"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_lib import svg, txt, leyenda, flecha as _flecha_svg  # noqa: E402
from render_diagramas import renderizar  # noqa: E402
from generar_semana7 import (  # noqa: E402
    caja, bloques, sin_marcas, runs_docx, sha256,
    AZUL, VERDE, GRIS, NARANJA, MORADO, ROJO,
)

FUENTE = Path(__file__).with_name("Semana11_Arquitectura_Datos_v0.1.md")
DESTINO = ROOT / "entregas/semana-11"
SALIDA = DESTINO / "borrador-v0.1"
FIGURAS = ROOT / "arquitectura/semana-11"
NOMBRE = "TISG_E01_S11_ArquitecturaDatos_v0.1_2026-12-11"
FECHA = "11/12/2026"
TITULO_DOC = "Arquitectura de datos y conocimiento — Grupo 1 — S11 v0.1"
PIE = "Grupo 1 · S11 Arquitectura de datos y conocimiento v0.1 · BORRADOR · pendiente de validación humana"


def flecha(pts, dash=None, w=2, mid=None):
    """Polilínea con punta dibujada como triángulo: PyMuPDF no renderiza marker-end."""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    largo = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 or 1
    ux, uy = (x2 - x1) / largo, (y2 - y1) / largo
    bx, by = x2 - 11 * ux, y2 - 11 * uy
    punta = (f'<polygon points="{x2:.1f},{y2:.1f} {bx - 5 * uy:.1f},{by + 5 * ux:.1f} '
             f'{bx + 5 * uy:.1f},{by - 5 * ux:.1f}" fill="#334155"/>')
    return _flecha_svg(pts, dash=dash, w=w, mid=mid).replace(' marker-end="url(#a0)"', "") + punta


def base(titulo, subtitulo, ancho, alto):
    return [
        txt(30, 39, titulo, size=25, bold=True),
        txt(30, 70, subtitulo, size=15),
        txt(30, alto - 55, f"UNMSM · FISI · Tendencias en Ingeniería de Software y Gestión · Grupo 1 · S11 · v0.1 · {FECHA}", size=14),
        txt(30, alto - 28, "Elaboración propia con asistencia IA · BORRADOR · pendiente de validación humana · diseño propuesto, no implementado", size=13),
    ]


# --------------------------------------------------------------------------
# Figuras
# --------------------------------------------------------------------------
def fig_arquitectura():
    W, H = 1400, 910
    b = base("Figura 1. Arquitectura objetivo de datos y conocimiento",
                        "Zonas separadas del ERP; carga por lotes; asistente RAG sin acceso al ERP ni al almacén de costos. [K] confirmado · [P] propuesto.", W, H)
    # Fuentes
    b.append(txt(30, 108, "Fuentes", size=17, bold=True))
    caja(b, 30, 120, 270, 160, "ERP CodeIgniter/MySQL [K]", [
        "DS-01 obras · DS-02 partidas", "DS-03 actividades", "DS-04 tareo (datos personales)",
        "DS-05 metrados · DS-06 compras", "DS-07 presupuesto", "Cuenta de solo lectura [P]"], NARANJA, fs=13, tfs=15)
    caja(b, 30, 310, 270, 100, "DS-09 Catálogo de unidades [P]", ["Aprobado por Costos", "Dato de referencia versionado"], NARANJA, fs=13, tfs=14)
    caja(b, 30, 505, 270, 120, "DS-10/13 Documentos aprobados", ["Contrato E-2, RF-01–RF-10,", "glosario, procedimientos", "Versionados en Git"], NARANJA, fs=13, tfs=14)
    # Zona analítica
    b.append(txt(330, 108, "Zona analítica · flujo por lotes (Golden Path 1, S10)", size=17, bold=True))
    etapas = [
        ("Aterrizaje", ["Extracto inmutable", "por lote_id", "Manifiesto: hash,", "corte y origen"], AZUL),
        ("Validación DQ", ["DQ-01–DQ-11", "POC-02 + reglas", "Digest del", "validador (S9)"], AZUL),
        ("Staging validado", ["Unidades", "homologadas", "HH agregadas,", "sin identidades"], AZUL),
        ("Almacén analítico", ["Data mart", "dimensional", "Hechos, dimensiones", "y ctl_lote"], VERDE),
        ("Consumo", ["Tablero previsto–", "ejecutado", "RLS por obra", "Revisión de Costos"], VERDE),
    ]
    xs = [330, 543, 756, 969, 1182]
    for x, (t, s, c) in zip(xs, etapas):
        caja(b, x, 120, 188, 160, t, s, c, fs=13, tfs=16)
    b.append(flecha([(300, 200), (330, 200)]))
    for x in xs[:-1]:
        b.append(flecha([(x + 188, 200), (x + 213, 200)]))
    caja(b, 543, 330, 188, 100, "Cuarentena", ["Lote RETENIDO", "+ diagnóstico JSON"], ROJO, fs=13, tfs=16)
    b.append(flecha([(637, 280), (637, 330)], mid=(665, 312, "falla")))
    b.append(txt(745, 372, "Corrección en la fuente autorizada y", size=13))
    b.append(txt(745, 392, "reintento con el mismo lote_id", size=13))
    b.append(flecha([(300, 360), (522, 360), (522, 260), (543, 260)]))
    b.append(txt(318, 350, "unidades válidas", size=12))
    # Zona de conocimiento
    b.append(txt(330, 493, "Zona de conocimiento (asistente RAG de S7)", size=17, bold=True))
    caja(b, 430, 505, 270, 120, "Índice documental", ["Búsqueda textual o híbrida", "Vectorial solo si la", "evaluación lo justifica"], AZUL, fs=13, tfs=16)
    caja(b, 790, 505, 290, 120, "Asistente RAG (S7)", ["Explica incidencias", "Cita documento y versión", "Sin cifras no respaldadas"], VERDE, fs=13, tfs=16)
    caja(b, 1150, 505, 220, 120, "Revisión humana", ["Costos acepta,", "corrige o rechaza"], MORADO, fs=13, tfs=16)
    b.append(flecha([(300, 565), (430, 565)]))
    b.append(flecha([(700, 565), (790, 565)]))
    b.append(flecha([(1080, 565), (1150, 565)]))
    b.append(flecha([(637, 430), (637, 465), (935, 465), (935, 505)], dash="7 5"))
    b.append(txt(760, 457, "diagnóstico JSON autorizado", size=12))
    b.append(txt(790, 650, "Sin acceso al ERP ni al almacén de costos en esta etapa.", size=13, bold=True))
    # Gobierno transversal
    caja(b, 30, 675, 1340, 100, "Gobierno transversal", [
        "Contrato de datos E-2 y ficha de catálogo por conjunto · linaje por lote_id, run_id y digest (ctl_lote) · "
        "retención por zona · acceso por rol, mínimo privilegio y RLS · observabilidad y SLI de S10 (integridad, trazabilidad, frescura)"],
        MORADO, fs=14, tfs=16)
    b.append(leyenda(30, 800, [("box", NARANJA, "Fuente"), ("box", AZUL, "Procesamiento / índice"), ("box", VERDE, "Destino / consumo"),
                               ("box", ROJO, "Retención de lote"), ("box", MORADO, "Gobierno / revisión humana")], ancho_col=270, cols=5))
    return svg(W, H, "".join(b))


def fig_modelo():
    W, H = 1400, 920
    b = base("Figura 2. Modelo analítico v0.2: esquema estrella, unidad y tablas de control",
                        "Amplía el modelo de S7 (ADR-04). Propuesto [P]; revisar con Costos antes de implementar. Cada fila de hechos lleva lote_id.", W, H)
    caja(b, 60, 120, 300, 100, "dim_obra", ["obra_id (clave)", "tipo, estado, fechas"], AZUL, fs=14)
    caja(b, 550, 120, 300, 100, "dim_partida", ["obra_id + partida_id", "descripción, categoría"], AZUL, fs=14)
    caja(b, 1040, 120, 300, 100, "dim_unidad · nueva", ["unidad_id, descripción", "factor aprobado (DS-09)"], NARANJA, fs=14)
    caja(b, 230, 290, 400, 150, "hecho_ejecucion", ["grano: obra · partida · periodo", "metrado, hh agregadas, costo_ejecutado", "unidad_id · lote_id (nuevos)"], VERDE, fs=14)
    caja(b, 770, 290, 400, 150, "hecho_presupuesto", ["grano: obra · partida · periodo · versión", "cantidad y costo previstos", "unidad_id · version_presupuesto · lote_id"], VERDE, fs=14)
    caja(b, 550, 510, 300, 100, "dim_tiempo", ["fecha/periodo", "año, mes, trimestre"], AZUL, fs=14)
    b.append(flecha([(210, 220), (210, 365), (230, 365)]))
    b.append(flecha([(700, 220), (700, 255), (430, 255), (430, 290)]))
    b.append(flecha([(700, 255), (970, 255), (970, 290)]))
    b.append(flecha([(1190, 220), (1190, 365), (1170, 365)]))
    b.append(txt(1200, 300, "unidad_id en", size=12))
    b.append(txt(1200, 316, "ambos hechos", size=12))
    b.append(flecha([(700, 510), (700, 475), (430, 475), (430, 440)]))
    b.append(flecha([(700, 475), (970, 475), (970, 440)]))
    b.append(flecha([(630, 365), (770, 365)], mid=(700, 352, "mismo grano")))
    caja(b, 60, 670, 600, 110, "ctl_lote · control (nueva)", [
        "lote_id, origen, corte, hash del extracto, versión de contrato y reglas,",
        "run_id, digest del código (S9), estado, conteos y totales conciliados"], MORADO, fs=14)
    caja(b, 740, 670, 600, 110, "ctl_incidencia · control (nueva)", [
        "lote_id, regla DQ, severidad, cantidad de filas afectadas",
        "Sin datos personales; detalle en cuarentena con acceso por rol"], MORADO, fs=14)
    b.append(flecha([(300, 440), (300, 670)], dash="7 5"))
    b.append(txt(310, 560, "lote_id (en ambos hechos)", size=13))
    b.append(flecha([(740, 725), (660, 725)], dash="7 5"))
    b.append(leyenda(60, 810, [("box", AZUL, "Dimensión"), ("box", NARANJA, "Dato de referencia nuevo"), ("box", VERDE, "Hecho"),
                               ("box", MORADO, "Control y linaje"), ("dashed", None, "Relación por lote_id")], ancho_col=265, cols=5))
    return svg(W, H, "".join(b))


def fig_flujo():
    W, H = 1400, 800
    b = base("Figura 3. Flujo de datos, puntos de control y linaje por lote",
                        "Cada paso deja evidencia y un estado explícito del lote; ninguna regla corrige datos de forma automática.", W, H)
    pasos = [
        ("1. Solicitar", "SOLICITADO", ["lote_id", "versión del", "contrato E-2"]),
        ("2. Extraer", "EXTRAÍDO", ["run_id, corte", "hash SHA-256", "del extracto"]),
        ("3. Validar", "VALIDADO", ["versión de reglas", "digest del", "validador (S9)"]),
        ("4. Transformar", "TRANSFORMADO", ["versión del", "código de", "transformación"]),
        ("5. Publicar", "PUBLICADO", ["conteos y totales", "conciliados (DQ-07)", "fila en ctl_lote"]),
        ("6. Consumir", "CONSUMIDO", ["versión del", "tablero y fecha", "de corte visible"]),
    ]
    ancho, gap, x0 = 205, 26, 30
    for i, (t, estado, ev) in enumerate(pasos):
        x = x0 + i * (ancho + gap)
        caja(b, x, 120, ancho, 85, t, [f"Estado: {estado}"], AZUL if i < 4 else VERDE, fs=13, tfs=17)
        caja(b, x, 250, ancho, 120, "Linaje registrado", ev, GRIS, fs=13, tfs=14)
        b.append(flecha([(x + ancho / 2, 205), (x + ancho / 2, 250)], dash="5 4"))
        if i < len(pasos) - 1:
            b.append(flecha([(x + ancho, 162), (x + ancho + gap, 162)]))
    xv = x0 + 2 * (ancho + gap) + ancho / 2
    caja(b, 300, 430, 440, 125, "Falla una regla bloqueante", [
        "Estado RETENIDO; el lote va a cuarentena con el",
        "diagnóstico JSON. Costos corrige en la fuente",
        "autorizada y se reintenta con el mismo lote_id."], ROJO, fs=13, tfs=16)
    b.append(flecha([(xv, 370), (xv, 430)], mid=(xv + 40, 405, "DQ falla")))
    b.append(flecha([(380, 430), (380, 370)], dash="7 5"))
    b.append(txt(390, 405, "reintento", size=13))
    caja(b, 780, 430, 590, 135, "Reglas DQ aplicadas en el paso 3", [
        "Bloqueantes: DQ-01 estructura, DQ-02 IDs, DQ-03 números,",
        "DQ-04 duplicados, DQ-05 correspondencia, DQ-06 unidad,",
        "DQ-09 datos personales, DQ-11 lote ya publicado.",
        "DQ-07 bloquea la publicación; DQ-08 y DQ-10 alertan."], MORADO, fs=13, tfs=16)
    caja(b, 30, 600, 1340, 105, "Pregunta inversa: ¿de dónde salió esta cifra del tablero?", [
        "Cifra del tablero → lote_id de la fila de hecho → ctl_lote (corte, hash, contrato, reglas) → digest y commit del código (S9) →",
        "extracto en aterrizaje → vista aprobada del ERP. Para el asistente RAG: respuesta → fragmento → documento → versión aprobada."],
        VERDE, fs=14, tfs=17)
    return svg(W, H, "".join(b))


def generar_figuras():
    FIGURAS.mkdir(parents=True, exist_ok=True)
    figs = {
        "figura-01-arquitectura-de-datos": fig_arquitectura,
        "figura-02-modelo-analitico-v02": fig_modelo,
        "figura-03-flujo-y-linaje": fig_flujo,
    }
    rutas = []
    for nombre, fn in figs.items():
        ruta = FIGURAS / (nombre + ".svg")
        ruta.write_text(fn(), encoding="utf-8")
        renderizar(ruta)
        rutas.append(ruta)
    return rutas


# --------------------------------------------------------------------------
# Exportación PDF y DOCX (mismo Markdown)
# --------------------------------------------------------------------------
def generar_docx(texto):
    from docx import Document
    from docx.shared import Cm, Pt
    from docx.enum.text import WD_BREAK
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.top_margin = s.bottom_margin = Cm(1.8)
    s.left_margin = s.right_margin = Cm(1.7)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Calibri", Pt(10)
    normal.paragraph_format.space_after = Pt(6)

    for tipo, valor in bloques(texto):
        if tipo == "titulo":
            nivel, titulo = valor
            doc.add_heading(sin_marcas(titulo), level=min(nivel, 3))
        elif tipo == "pagebreak":
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif tipo == "cita":
            doc.add_paragraph().add_run(sin_marcas(valor)).italic = True
        elif tipo == "tabla":
            tabla = doc.add_table(rows=1, cols=len(valor[0]))
            tabla.style = "Light Shading Accent 1"
            for j, celda in enumerate(valor[0]):
                tabla.rows[0].cells[j].text = sin_marcas(celda)
            tabla.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
            for fila in valor[1:]:
                for celda, contenido in zip(tabla.add_row().cells, fila):
                    celda.text = sin_marcas(contenido)
            for fila in tabla.rows:
                fila._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
                for celda in fila.cells:
                    for parrafo in celda.paragraphs:
                        for run in parrafo.runs:
                            run.font.size = Pt(8)
            doc.add_paragraph()
        elif tipo == "imagen":
            alt, ruta = valor
            doc.add_picture(str((FUENTE.parent / ruta).resolve()), width=Cm(17.5))
            doc.add_paragraph(alt, style="Caption")
        elif valor.startswith("- "):
            runs_docx(doc.add_paragraph(style="List Bullet"), valor[2:])
        else:
            runs_docx(doc.add_paragraph(), valor)
    pie = s.footer.paragraphs[0]
    pie.text = PIE + " · "
    campo = OxmlElement("w:fldSimple")
    campo.set(qn("w:instr"), "PAGE")
    pie._p.append(campo)
    doc.core_properties.title = TITULO_DOC
    doc.core_properties.author = "Grupo 1 — revisión humana pendiente"
    ruta = SALIDA / (NOMBRE + ".docx")
    doc.save(ruta)
    return ruta


def generar_pdf(texto):
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, LongTable, TableStyle,
                                    Image, Spacer, KeepTogether, PageBreak)
    from PIL import Image as PILImage

    fonts = Path("C:/Windows/Fonts")
    pdfmetrics.registerFont(TTFont("S11", str(fonts / "arial.ttf")))
    pdfmetrics.registerFont(TTFont("S11-Bold", str(fonts / "arialbd.ttf")))
    pdfmetrics.registerFontFamily("S11", normal="S11", bold="S11-Bold", italic="S11", boldItalic="S11-Bold")
    estilos = getSampleStyleSheet()
    for estilo in estilos.byName.values():
        estilo.fontName = "S11"
    estilos["BodyText"].fontSize = 9
    estilos["BodyText"].leading = 13
    for nombre in ("Heading1", "Heading2", "Heading3"):
        estilos[nombre].keepWithNext = True
    estilos.add(ParagraphStyle("Celda", fontName="S11", fontSize=7.5, leading=10, alignment=TA_LEFT, splitLongWords=True))
    estilos.add(ParagraphStyle("PieImagen", fontName="S11", fontSize=8, leading=10, spaceAfter=10))
    estilos.add(ParagraphStyle("Cita", fontName="S11", fontSize=9, leading=13, leftIndent=10,
                               textColor=colors.HexColor("#334155"), spaceAfter=8))
    estilos.add(ParagraphStyle("Vineta", parent=estilos["BodyText"], leftIndent=14, bulletIndent=4))

    elementos = []
    ancho = A4[0] - 3.4 * cm

    def xml(t):
        t = escape(t, quote=False)
        t = re.sub(r"`(.*?)`", r'<font face="Courier">\1</font>', t)
        t = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", t)
        return re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)

    for tipo, valor in bloques(texto):
        if tipo == "titulo":
            nivel, titulo = valor
            estilo = "Title" if nivel == 1 else "Heading" + str(min(nivel - 1, 3))
            elementos.append(Paragraph(xml(titulo), estilos[estilo]))
        elif tipo == "pagebreak":
            elementos.append(PageBreak())
        elif tipo == "cita":
            elementos.append(Paragraph(xml(valor), estilos["Cita"]))
        elif tipo == "tabla":
            datos = [[Paragraph(xml(c), estilos["Celda"]) for c in fila] for fila in valor]
            pesos = [max(10, min(52, max(len(sin_marcas(f[j])) for f in valor))) for j in range(len(valor[0]))]
            minimo = 32
            restante = ancho - minimo * len(pesos)
            anchos = [minimo + restante * p / sum(pesos) for p in pesos]
            tabla = LongTable(datos, colWidths=anchos, repeatRows=1, hAlign="LEFT")
            tabla.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DBEAFE")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]))
            elementos.extend([tabla, Spacer(1, 8)])
        elif tipo == "imagen":
            alt, relativa = valor
            ruta = (FUENTE.parent / relativa).resolve()
            with PILImage.open(ruta) as imagen:
                w, h = imagen.size
            elementos.append(KeepTogether([
                Image(str(ruta), width=ancho, height=ancho * h / w),
                Paragraph(xml(alt), estilos["PieImagen"])]))
        elif valor.startswith("- "):
            elementos.append(Paragraph(xml(valor[2:]), estilos["Vineta"], bulletText="•"))
        else:
            elementos.append(Paragraph(xml(valor), estilos["BodyText"]))

    def pie(canvas, documento):
        canvas.setFont("S11", 8)
        canvas.drawString(1.7 * cm, 1.0 * cm, PIE)
        canvas.drawRightString(A4[0] - 1.7 * cm, 1.0 * cm, str(documento.page))

    ruta = SALIDA / (NOMBRE + ".pdf")
    documento = SimpleDocTemplate(str(ruta), pagesize=A4, leftMargin=1.7 * cm, rightMargin=1.7 * cm,
                                  topMargin=1.7 * cm, bottomMargin=1.7 * cm,
                                  title=TITULO_DOC, author="Grupo 1")
    documento.build(elementos, onFirstPage=pie, onLaterPages=pie)
    return ruta


def generar_manifiesto(rutas_figuras):
    archivos = [FUENTE, Path(__file__), SALIDA / (NOMBRE + ".pdf"), SALIDA / (NOMBRE + ".docx")]
    for r in rutas_figuras:
        archivos += [r.with_suffix("." + ext) for ext in ("svg", "pdf", "png")]
    manifiesto = {
        "fecha_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "estado": "BORRADOR - pendiente de revision del equipo",
        "build": "s11-v0.1",
        "nombre_base": NOMBRE,
        "sha256": {p.relative_to(ROOT).as_posix(): sha256(p) for p in sorted(archivos) if p.exists()},
    }
    ruta = DESTINO / "manifiesto_v0.1.json"
    ruta.write_text(json.dumps(manifiesto, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return ruta


def main():
    if (SALIDA / (NOMBRE + ".pdf")).exists():
        raise SystemExit(f"Ya existe {SALIDA / (NOMBRE + '.pdf')}. No se sobrescriben entregas: crear una versión nueva.")
    SALIDA.mkdir(parents=True, exist_ok=True)
    rutas = generar_figuras()
    texto = FUENTE.read_text(encoding="utf-8")
    for r in (generar_pdf(texto), generar_docx(texto), generar_manifiesto(rutas)):
        print(f"[OK] {r.relative_to(ROOT)}")
    print(f"[OK] {len(rutas)} figuras SVG/PDF/PNG en {FIGURAS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
