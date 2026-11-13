#!/usr/bin/env python3
"""Genera el entregable S7 (arquitectura técnica): figuras SVG/PDF/PNG, PDF y DOCX
desde el mismo Markdown, y manifiesto con SHA-256.

Reutiliza svg_lib / render_diagramas (carpeta arquitectura/) y el patrón editorial
de artefactos_hito.py. No modifica entregas históricas. Ambos formatos proceden del
mismo Markdown. Elaboración asistida por IA; pendiente de validación humana.
"""

from html import escape
from pathlib import Path
import hashlib
import json
import re
import sys
import textwrap
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "arquitectura"))
from svg_lib import svg, rect, txt, multi, flecha, leyenda  # noqa: E402
from render_diagramas import renderizar  # noqa: E402

FUENTE = Path(__file__).with_name("Semana7_Arquitectura_Tecnica_v0.1.md")
DESTINO = ROOT / "entregas/semana-07"
FIGURAS = ROOT / "arquitectura/semana-07"
NOMBRE = "TISG_E01_S07_ArquitecturaTecnica_v0.1_BORRADOR"
FECHA = "13/11/2026"
PIE = "Grupo 1 · S7 Arquitectura técnica v0.1 · BORRADOR · pendiente de validación humana"

# Paleta coherente con svg_lib
AZUL = ("#DBEAFE", "#1D4ED8")
VERDE = ("#DCFCE7", "#15803D")
GRIS = ("#F1F5F9", "#64748B")
NARANJA = ("#FFF7ED", "#B45309")
MORADO = ("#EDE9FE", "#6D28D9")
ROJO = ("#FEE2E2", "#B91C1C")


# --------------------------------------------------------------------------
# Utilidades de dibujo (mismo estilo que generar_revision_v12.py)
# --------------------------------------------------------------------------
def base(titulo, subtitulo, ancho=1400, alto=1000):
    return [
        txt(30, 39, titulo, size=25, bold=True),
        txt(30, 70, subtitulo, size=15),
        txt(30, alto - 55, f"UNMSM · FISI · Tendencias en Ingeniería de Software y Gestión · Grupo 1 · S7 · v0.1 · {FECHA}", size=14),
        txt(30, alto - 28, "Elaboración propia con asistencia IA · BORRADOR · pendiente de validación humana · no representa inventario empresarial observado", size=13),
    ]


def caja(b, x, y, w, h, titulo, textos, color=AZUL, fs=16, tfs=None):
    tfs = tfs or (fs + 3)
    b.append(rect(x, y, w, h, *color))
    b.append(txt(x + 14, y + 26, titulo, size=tfs, bold=True))
    lineas = []
    ancho_col = max(12, int((w - 30) / (fs * 0.56)))
    for t in textos:
        lineas.extend(textwrap.wrap(t, width=ancho_col))
    y0 = y + 26 + tfs + 6
    if y0 + len(lineas) * (fs + 5) > y + h:
        raise ValueError(f"Contenido excede caja: {titulo}")
    b.append(multi(x + 14, y0, lineas, size=fs, anchor="start", lh=fs + 5))


# --------------------------------------------------------------------------
# Figuras
# --------------------------------------------------------------------------
def fig_contexto():
    W, H = 1400, 1120
    b = base("Figura 1. Vista de contexto y fronteras del ERP",
             "Actores = roles del escenario [S]; terceros sin contrato/API inventado. F1/F2/F3 = fronteras donde cambian los controles.", W, H)
    actores = ["Gerencia", "Costos / Presupuestos", "Obra / Administración", "Compras / Logística", "TI"]
    ancho = 250
    for i, a in enumerate(actores):
        caja(b, 35 + i * (ancho + 12), 110, ancho, 78, a, ["Rol interno [S]"], NARANJA, fs=13, tfs=15)
    b.append(flecha([(700, 188), (700, 250)], mid=(720, 224, "F1 · sesión/autorización (por validar)")))
    b.append(rect(35, 250, 1330, 430, "#FFFFFF", "#475569", dash="8 5", rx=8, sw=2))
    b.append(txt(55, 285, "Frontera del sistema · ERP propio CodeIgniter/MySQL [K]", size=20, bold=True))
    caja(b, 65, 315, 720, 330, "N2 · Entorno de aplicación PHP [S]", [
        "CodeIgniter [K]; versión ND.",
        "Módulos conceptuales: obras, partidas, actividades, tareo/HH, metrados, costos/presupuesto.",
        "Lógica de negocio y controles de aplicación: por levantar."], AZUL, fs=15)
    caja(b, 940, 315, 395, 330, "N3 · MySQL [K]", [
        "Datos operacionales e históricos.",
        "Versión, hosting, volumen, respaldo y accesos: ND.",
        "Acceso solo por la aplicación [S]."], VERDE, fs=15)
    b.append(flecha([(785, 470), (940, 470)], mid=(862, 448, "F2 · datos")))
    b.append(txt(862, 500, "acceso solo por app", size=13, anchor="middle"))
    b.append(flecha([(35, 620), (20, 620), (20, 760), (300, 760), (300, 800)], mid=(560, 745, "F3 · salida del perímetro operativo [S-23]")))
    caja(b, 65, 800, 640, 150, "N4 · Área de exportación y planillas [S-23]", [
        "Costos consolida CSV/documentos; acceso autorizado propuesto.",
        "Sin producto ofimático confirmado."], GRIS, fs=15)
    caja(b, 940, 800, 395, 150, "Terceros / contexto", [
        "Clientes, proveedores, banca, OSE.",
        "Intercambio documental/comercial.",
        "Contratos/API: ND; sin acceso directo a BD."], MORADO, fs=14)
    b.append(leyenda(35, 975, [
        ("box", NARANJA, "Actor / rol del escenario"),
        ("box", AZUL, "Aplicación"),
        ("box", VERDE, "Datos"),
        ("box", MORADO, "Tercero"),
    ], ancho_col=330, cols=4))
    return svg(W, H, "".join(b))


def fig_asis():
    W, H = 1400, 1120
    b = base("Figura 2. Vista AS-IS: topología lógica, módulos y fronteras",
             "K = stack aclarado por el equipo; S = supuesto del escenario; ND = desconocido. Flecha = acceso/intercambio conceptual, no protocolo instalado.", W, H)
    caja(b, 35, 110, 1330, 120, "N1 [S-22] · Puesto / navegador y roles funcionales", [
        "Gerencia · Costos/Presupuestos · Obra/Administración · Compras/Logística · TI.",
        "Dispositivos, sedes, red y autenticación reales: ND. No se inventan equipos ni personas."], NARANJA, fs=15)
    b.append(flecha([(400, 230), (400, 285)], mid=(680, 262, "F1: usuario–ERP; sesión/permisos por validar")))
    b.append(rect(35, 285, 1330, 360, *GRIS, dash="8 5", rx=8))
    b.append(txt(55, 315, "Frontera operacional del ERP [S-22]: nodos lógicos, no servidores físicos confirmados", size=18, bold=True))
    caja(b, 65, 345, 745, 285, "N2 [S] · Entorno de aplicación PHP", [
        "ERP propio CodeIgniter [K, S-14]. Versión: ND.",
        "Módulos conceptuales: obras, partidas, actividades, tareo/HH, metrados y costos/presupuesto.",
        "Topología y controles de aplicación: supuestos/por levantar."], AZUL, fs=15)
    caja(b, 960, 345, 375, 285, "N3 · MySQL [K]", [
        "Datos operacionales e históricos.",
        "Versión, hosting, volumen, respaldo y accesos: ND.",
        "Separación lógica [S]."], VERDE, fs=15)
    b.append(flecha([(810, 470), (960, 470)], mid=(885, 448, "F2: datos")))
    b.append(txt(885, 505, "acceso solo por app [S]", size=13, anchor="middle"))
    b.append(flecha([(65, 590), (20, 590), (20, 720), (300, 720), (300, 760)], mid=(620, 706, "F3: exportación fuera del ERP [S-23]")))
    caja(b, 65, 760, 745, 150, "N4 [S-23] · Área de exportación y planillas", [
        "Costos consolida CSV/documentos del escenario; acceso autorizado propuesto.",
        "Sin producto ofimático confirmado; no prueba de interfaz instalada."], GRIS, fs=15)
    caja(b, 960, 760, 375, 150, "Terceros / contexto", [
        "Clientes, proveedores, banca y OSE.",
        "Contratos/API: ND; sin acceso directo a BD."], NARANJA, fs=14)
    b.append(txt(55, 935, "N2/N3 pueden compartir host: no se afirma nube, dos servidores, IP, SO, firewall o red real.", size=16))
    return svg(W, H, "".join(b))


def fig_datos():
    W, H = 1400, 1050
    b = base("Figura 3. Vista de datos AS-IS: cadena, cardinalidad y granularidad",
             "Modelo del proceso; no claves foráneas ni relaciones físicas verificadas. Azul/verde = proceso/datos; flecha = asociación o derivación.", W, H)
    for x, titulo, lineas in [
        (40, "Obra", ["Identificador y contexto", "Una obra: varias partidas"]),
        (505, "Partida", ["Código + unidad por obra", "ID compuesto obra+partida", "Una partida: actividades"]),
        (970, "Actividad", ["Unidad de trabajo", "Fecha/periodo asociado"]),
    ]:
        caja(b, x, 130, 390, 165, titulo, lineas, AZUL, fs=15)
    b.append(flecha([(430, 210), (505, 210)]))
    b.append(flecha([(895, 210), (970, 210)]))
    b.append(txt(432, 195, "1 : N", size=13))
    b.append(txt(897, 195, "1 : N", size=13))
    caja(b, 40, 405, 390, 195, "Tareo / horas-hombre", ["HH por actividad/periodo", "Identidades anonimizadas", "HH no son costo sin tarifa"], VERDE, fs=15)
    caja(b, 505, 405, 390, 195, "Rendimientos derivados", ["HH/unidad = HH / metrado", "Productividad = metrado/HH", "Denominador cero: ND"], VERDE, fs=15)
    caja(b, 970, 405, 390, 195, "Metrados", ["Cantidad y unidad ejecutada", "Mismo contexto/periodo", "No depende del tareo"], VERDE, fs=15)
    b.append(flecha([(1165, 295), (1165, 345), (235, 345), (235, 405)]))
    b.append(flecha([(1165, 295), (1165, 405)]))
    b.append(flecha([(430, 500), (505, 500)]))
    b.append(flecha([(970, 500), (895, 500)]))
    caja(b, 175, 720, 460, 175, "Costos de ejecución", ["Materiales + mano de obra + otros", "Evitar doble conteo y tarifas inventadas"], AZUL, fs=15)
    caja(b, 815, 720, 460, 175, "Histórico → presupuesto", ["Costo/unidad por obra/partida/periodo", "Comparabilidad antes de reutilizar"], VERDE, fs=15)
    b.append(flecha([(235, 600), (235, 720)]))
    b.append(flecha([(1165, 600), (1165, 660), (550, 660), (550, 720)]))
    b.append(flecha([(635, 805), (815, 805)]))
    b.append(txt(45, 108, "Secuencia: Obra → Partida → Actividad → HH → Metrados/Rendimientos → Costos → Histórico; no causalidad entre mediciones.", size=15))
    b.append(txt(45, 940, "Tareo y metrado se vinculan por obra/partida/actividad/periodo; no por una FK confirmada.", size=16))
    return svg(W, H, "".join(b))


def fig_tobe():
    W, H = 1400, 1120
    b = base("Figura 4. Vista TO-BE: capas, flujo por lotes y destino analítico separado",
             "Proporcional y propuesto [P]; no implementado. Sin escritura de costos al ERP; sin duplicar venta/facturación/planilla.", W, H)
    etapas = [
        ("ERP CodeIgniter/MySQL", ["Fuente operacional e histórica", "Cuenta de solo lectura [P]"], NARANJA),
        ("Extracción por lotes", ["Lotes acotados, ventana", "y límite de duración"], AZUL),
        ("Staging aislado", ["Separación y", "reconciliación"], AZUL),
        ("Validación y transformación", ["SQL/Python versionado", "idempotente, con pruebas"], AZUL),
        ("Almacenamiento analítico", ["Hechos y dimensiones", "MySQL analítico [candidato]"], VERDE),
        ("Modelo / tablero", ["Previsto–ejecutado", "Power BI Desktop [candidato]"], VERDE),
        ("Revisión de Costos", ["Validación y decisión", "humana"], MORADO),
    ]
    x = 35
    ancho = 185
    for i, (t, s, c) in enumerate(etapas):
        caja(b, x, 135, ancho, 150, t, s, c, fs=12, tfs=13)
        if i < len(etapas) - 1:
            b.append(flecha([(x + ancho, 210), (x + ancho + 12, 210)]))
        x += ancho + 12
    b.append(txt(35, 320, "Restricciones del TO-BE", size=20, bold=True))
    restr = [
        ("No escribir resultados de costo en el ERP", "La explotación analítica es de solo lectura respecto a la fuente."),
        ("No duplicar venta, facturación ni planilla", "El alcance analítico no replica sistemas transaccionales."),
        ("No exponer MySQL a Internet", "Acceso por cuenta de solo lectura y vistas aprobadas."),
        ("No enviar datos personales a SaaS sin autorización", "Anonimizar en analítica; RLS limita al rol Viewer."),
    ]
    y = 355
    for t, d in restr:
        caja(b, 35, y, 650, 95, t, [d], ROJO, fs=14, tfs=15)
        y += 105
    caja(b, 720, 355, 645, 200, "Base mínima de operación", [
        "Script/programador aprobado, SQL/Python, Git, pruebas y logs.",
        "Observabilidad: estado, duración y frescura de la carga (E-7).",
        "Logs, alerta simple y recuperación ensayada."], AZUL, fs=15)
    caja(b, 720, 575, 645, 285, "Herramientas condicionadas (proporcionalidad)", [
        "Réplica: solo si no hay ventana segura.",
        "Airflow: solo si hay dependencias/reintentos ingobernables.",
        "dbt: solo si hay muchos modelos y soporte compatible.",
        "Prometheus/Grafana: solo si hay servicios/alertas sostenidos.",
        "CI: solo si hay repo/runner/secretos autorizados.",
        "Fuera del primer TO-BE: RAG, agentes, eventos, lakehouse."], VERDE, fs=15)
    return svg(W, H, "".join(b))


def fig_modelo():
    W, H = 1400, 1050
    b = base("Figura 5. Vista de datos TO-BE: esquema estrella y contrato de datos",
             "Modelo propuesto [P] y acotado; revisar con Costos antes de implementar (ADR-04). Clave compuesta obra+partida.", W, H)
    # dimensiones
    caja(b, 60, 150, 320, 150, "dim_obra [dimensión]", ["obra_id (clave)", "contexto, estado"], AZUL, fs=15)
    caja(b, 1020, 150, 320, 150, "dim_partida [dimensión]", ["obra_id+partida_id (compuesta)", "unidad, categoría"], AZUL, fs=15)
    caja(b, 540, 720, 320, 150, "dim_tiempo [dimensión]", ["fecha/periodo", "año, mes, trimestre"], AZUL, fs=15)
    # hechos
    caja(b, 430, 380, 260, 175, "hecho_ejecucion", ["metrado_ejecutado", "hh", "costo_ejecutado", "(medidas aditivas)"], VERDE, fs=14)
    caja(b, 710, 380, 260, 175, "hecho_presupuesto", ["cantidad_presupuestada", "costo_previsto", "(medidas aditivas)"], VERDE, fs=14)
    # flechas dims -> hechos
    b.append(flecha([(220, 300), (220, 470), (430, 470)]))
    b.append(flecha([(1180, 300), (1180, 470), (970, 470)]))
    b.append(flecha([(700, 720), (700, 555)]))
    b.append(flecha([(560, 470), (710, 470)], mid=(635, 450, "mismo grano")))
    # contrato
    caja(b, 60, 380, 320, 300, "Contrato de datos (E-2)", [
        "Acordar antes de extraer:",
        "· identificadores",
        "· unidades",
        "· granularidad",
        "· permisos",
        "Custodio de datos (Costos)",
        "aprueba unidades y granularidad.",
        "Sin contrato no avanza la carga."], MORADO, fs=14)
    b.append(leyenda(60, 935, [("box", AZUL, "Dimensión"), ("box", VERDE, "Hecho"), ("box", MORADO, "Contrato/gobierno")], ancho_col=340, cols=3))
    return svg(W, H, "".join(b))


def fig_dependencias():
    W, H = 1400, 1050
    b = base("Figura 6. Mapa de dependencias de habilitadores del TO-BE",
             "Prerrequisitos con criterios de avance; no ruta crítica con duraciones (no se estiman tiempos).", W, H)
    caja(b, 560, 115, 280, 105, "F-01 · Alcance y datos", ["Validación humana y política", "Equipo / Gerencia"], NARANJA, fs=14)
    b.append(flecha([(700, 220), (700, 265)]))
    caja(b, 120, 265, 300, 110, "E-1 · Formación mínima", ["Evaluación de skills y guía", "TI / Costos"], AZUL, fs=14)
    caja(b, 520, 265, 360, 110, "E-2 · Contrato de datos", ["IDs, unidades, granularidad, permisos", "Costos / datos"], AZUL, fs=14)
    caja(b, 980, 265, 300, 110, "E-8 · Pruebas / revisión", ["Versionado y pruebas", "TI / revisor"], AZUL, fs=14)
    b.append(flecha([(620, 320), (420, 320)]))
    b.append(flecha([(880, 320), (980, 320)]))
    b.append(flecha([(700, 375), (700, 420)]))
    caja(b, 520, 420, 360, 105, "E-3 · Extracto aislado", ["Manifiesto y separación de objetivos", "TI"], AZUL, fs=14)
    b.append(flecha([(700, 525), (700, 570)]))
    caja(b, 520, 570, 360, 105, "E-4 · Validación y carga", ["Pruebas, conciliación y repetición", "TI"], AZUL, fs=14)
    b.append(flecha([(700, 675), (700, 720)]))
    caja(b, 520, 720, 360, 105, "E-5 · Modelo separado", ["Hechos y fórmulas revisados", "TI / Costos"], VERDE, fs=14)
    b.append(flecha([(880, 622), (980, 622), (980, 470), (880, 470)], mid=(1080, 545, "E-7 · logs/recuperación (de E-4)")))
    caja(b, 980, 720, 300, 105, "E-6 · BI y permisos", ["Casos de uso/acceso revisados", "Costos / TI"], VERDE, fs=14)
    b.append(flecha([(880, 772), (980, 772)]))
    b.append(flecha([(700, 825), (700, 870)]))
    b.append(flecha([(1130, 825), (1130, 870)]))
    caja(b, 720, 870, 300, 105, "E-9 · Evaluación del piloto", ["Medir H1/H2/H3 antes de escalar", "Costos / equipo"], MORADO, fs=13)
    b.append(flecha([(870, 975), (870, 1000)]))
    b.append(txt(885, 1005, "E-10 · Revisar Radar/arquitectura: continuar/modificar/detener documentado (Equipo)", size=13))
    return svg(W, H, "".join(b))


def generar_figuras():
    FIGURAS.mkdir(parents=True, exist_ok=True)
    figs = {
        "figura-01-contexto-y-fronteras": fig_contexto,
        "figura-02-arquitectura-as-is": fig_asis,
        "figura-03-modelo-de-datos-as-is": fig_datos,
        "figura-04-arquitectura-to-be": fig_tobe,
        "figura-05-modelo-analitico": fig_modelo,
        "figura-06-mapa-de-dependencias": fig_dependencias,
    }
    rutas = []
    for nombre, fn in figs.items():
        ruta = FIGURAS / (nombre + ".svg")
        ruta.write_text(fn(), encoding="utf-8")
        renderizar(ruta)
        rutas.append(ruta)
    return rutas


# --------------------------------------------------------------------------
# Tokenizador Markdown -> bloques (maneja pagebreak, citas, tablas, imágenes)
# --------------------------------------------------------------------------
def bloques(texto):
    lineas = texto.splitlines()
    i = 0
    while i < len(lineas):
        ln = lineas[i].strip()
        if ln.startswith("<!--"):
            if "pagebreak" in ln:
                yield "pagebreak", None
            i += 1
            continue
        if not ln or ln == "---":
            i += 1
            continue
        if ln.startswith(">"):
            cita = []
            while i < len(lineas) and lineas[i].strip().startswith(">"):
                cita.append(lines_strip(lineas[i]))
                i += 1
            yield "cita", " ".join(x for x in cita if x)
            continue
        if ln.startswith("|"):
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                celdas = [c.strip() for c in lineas[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in celdas):
                    filas.append(celdas)
                i += 1
            if filas:
                yield "tabla", filas
            continue
        imagen = re.fullmatch(r"!\[(.*?)\]\((.*?)\)", ln)
        if imagen:
            yield "imagen", imagen.groups()
            i += 1
            continue
        encabezado = re.match(r"^(#{1,6})\s+(.*)", ln)
        if encabezado:
            yield "titulo", (len(encabezado.group(1)), encabezado.group(2))
            i += 1
            continue
        yield "parrafo", ln
        i += 1


def lines_strip(s):
    return s.strip().lstrip(">").strip()


def sin_marcas(t):
    return t.replace("**", "").replace("`", "")


def runs_docx(doc, texto):
    for fragmento in re.split(r"(\*\*.*?\*\*|`.*?`)", texto):
        run = doc.add_run(sin_marcas(fragmento))
        run.bold = fragmento.startswith("**")
        if fragmento.startswith("`") and fragmento.endswith("`"):
            run.font.name = "Consolas"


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
            p = doc.add_paragraph()
            p.add_run().add_break(WD_BREAK.PAGE)
        elif tipo == "cita":
            p = doc.add_paragraph()
            run = p.add_run(sin_marcas(valor))
            run.italic = True
        elif tipo == "tabla":
            tabla = doc.add_table(rows=1, cols=len(valor[0]))
            tabla.style = "Light Shading Accent 1"
            for j, celda in enumerate(valor[0]):
                tabla.rows[0].cells[j].text = sin_marcas(celda)
            repetir = OxmlElement("w:tblHeader")
            tabla.rows[0]._tr.get_or_add_trPr().append(repetir)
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
        else:
            p = doc.add_paragraph()
            runs_docx(p, valor)
    pie = s.footer.paragraphs[0]
    pie.text = PIE + " · "
    campo = OxmlElement("w:fldSimple")
    campo.set(qn("w:instr"), "PAGE")
    pie._p.append(campo)
    doc.core_properties.title = "Arquitectura técnica — Grupo 1 — S7 v0.1"
    doc.core_properties.author = "Grupo 1 — revisión humana pendiente"
    ruta = DESTINO / (NOMBRE + ".docx")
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
    pdfmetrics.registerFont(TTFont("Hito", str(fonts / "arial.ttf")))
    pdfmetrics.registerFont(TTFont("Hito-Bold", str(fonts / "arialbd.ttf")))
    pdfmetrics.registerFontFamily("Hito", normal="Hito", bold="Hito-Bold", italic="Hito", boldItalic="Hito-Bold")
    estilos = getSampleStyleSheet()
    for estilo in estilos.byName.values():
        estilo.fontName = "Hito"
    estilos["BodyText"].fontSize = 9
    estilos["BodyText"].leading = 13
    for nombre in ("Heading1", "Heading2", "Heading3"):
        estilos[nombre].keepWithNext = True
    estilos.add(ParagraphStyle("Celda", fontName="Hito", fontSize=7.5, leading=10, alignment=TA_LEFT, splitLongWords=True))
    estilos.add(ParagraphStyle("PieImagen", fontName="Hito", fontSize=8, leading=10, spaceAfter=10))
    estilos.add(ParagraphStyle("Cita", fontName="Hito", fontSize=9, leading=13, leftIndent=10, textColor=colors.HexColor("#334155"), spaceAfter=8))

    elementos = []
    ancho = A4[0] - 3.4 * cm

    def xml(t):
        t = escape(t).replace("`", "")
        return re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", t)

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
        else:
            elementos.append(Paragraph(xml(valor), estilos["BodyText"]))

    def pie(canvas, documento):
        canvas.setFont("Hito", 8)
        canvas.drawString(1.7 * cm, 1.0 * cm, PIE)
        canvas.drawRightString(A4[0] - 1.7 * cm, 1.0 * cm, str(documento.page))

    ruta = DESTINO / (NOMBRE + ".pdf")
    documento = SimpleDocTemplate(str(ruta), pagesize=A4, leftMargin=1.7 * cm, rightMargin=1.7 * cm,
                                  topMargin=1.7 * cm, bottomMargin=1.7 * cm,
                                  title="Arquitectura técnica — Grupo 1 — S7 v0.1", author="Grupo 1")
    documento.build(elementos, onFirstPage=pie, onLaterPages=pie)
    return ruta


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def generar_manifiesto(rutas_figuras):
    DESTINO.mkdir(parents=True, exist_ok=True)
    archivos = {
        str(FUENTE.relative_to(ROOT).as_posix()): FUENTE,
        str((DESTINO / (NOMBRE + ".pdf")).relative_to(ROOT).as_posix()): DESTINO / (NOMBRE + ".pdf"),
        str((DESTINO / (NOMBRE + ".docx")).relative_to(ROOT).as_posix()): DESTINO / (NOMBRE + ".docx"),
    }
    for r in rutas_figuras:
        for ext in ("svg", "pdf", "png"):
            p = r.with_suffix("." + ext)
            if p.exists():
                archivos[str(p.relative_to(ROOT).as_posix())] = p
    for extra in (DESTINO / "README.md", ROOT / "fuentes/semana-07/VERIFICACION_FUENTES.md"):
        if extra.exists():
            archivos[str(extra.relative_to(ROOT).as_posix())] = extra
    manifiesto = {
        "fecha_utc": datetime.now(timezone.utc).isoformat(),
        "estado": "BORRADOR - pendiente de revision del equipo",
        "build": "s7-v0.1",
        "nombre_base": NOMBRE,
        "sha256": {k: sha256(v) for k, v in sorted(archivos.items())},
    }
    ruta = DESTINO / "manifiesto_v0.1.json"
    ruta.write_text(json.dumps(manifiesto, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return ruta


def main():
    if DESTINO.exists() and (DESTINO / (NOMBRE + ".pdf")).exists():
        raise SystemExit(f"Destino ya contiene el PDF: {DESTINO / (NOMBRE + '.pdf')}. No se sobrescriben entregas.")
    DESTINO.mkdir(parents=True, exist_ok=True)
    rutas = generar_figuras()
    texto = FUENTE.read_text(encoding="utf-8")
    pdf = generar_pdf(texto)
    docx = generar_docx(texto)
    man = generar_manifiesto(rutas)
    for r in (pdf, docx, man):
        print(f"[OK] {r.relative_to(ROOT)}")
    print(f"[OK] {len(rutas)} figuras SVG/PDF/PNG en {FIGURAS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
