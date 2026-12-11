# Semana 11 · Arquitectura de datos y conocimiento

Borrador v0.1 · 11/12/2026 · Grupo 1 · Pendiente de revisión humana.

| Artefacto | Enlace |
|---|---|
| Informe | [PDF](borrador-v0.1/TISG_E01_S11_ArquitecturaDatos_v0.1_2026-12-11.pdf) · [DOCX](borrador-v0.1/TISG_E01_S11_ArquitecturaDatos_v0.1_2026-12-11.docx) · [Markdown](../../documentos/proyecto/Semana11_Arquitectura_Datos_v0.1.md) |
| Diagrama de arquitectura de datos | [SVG editable](../../arquitectura/semana-11/figura-01-arquitectura-de-datos.svg) · [PNG](../../arquitectura/semana-11/figura-01-arquitectura-de-datos.png) · [PDF](../../arquitectura/semana-11/figura-01-arquitectura-de-datos.pdf) |
| Modelo analítico v0.2 | [SVG editable](../../arquitectura/semana-11/figura-02-modelo-analitico-v02.svg) · [PNG](../../arquitectura/semana-11/figura-02-modelo-analitico-v02.png) |
| Flujo y linaje por lote | [SVG editable](../../arquitectura/semana-11/figura-03-flujo-y-linaje.svg) · [PNG](../../arquitectura/semana-11/figura-03-flujo-y-linaje.png) |
| Exposición | [Guion, visuales y preguntas de defensa](INSUMOS_DIAPOSITIVAS.md) |
| Trazabilidad | [Fuentes verificadas](../../fuentes/semana-11/VERIFICACION_FUENTES.md) · [Decisiones y contribuciones](../../gestion/registros/Registro_Semana11_v0.1.md) · [Manifiesto SHA-256](manifiesto_v0.1.json) |

## Cobertura de la guía (sección 11, Semana 11)

| Exigencia | Dónde está |
|---|---|
| Inventario de fuentes de datos | Informe §2 (DS-01–DS-14) |
| Clasificación por criticidad/sensibilidad y responsables | Informe §3 |
| Arquitectura objetivo de datos | Informe §4 y Figuras 1–2 |
| Flujo de datos desde origen hasta consumo | Informe §5 y Figura 3 |
| Controles de calidad, catálogo, linaje, retención y acceso | Informe §7 |
| Justificación de centralización/descentralización y componentes | Informe §4.2 y §8 |
| Evidencia: diagrama de arquitectura de datos | Figura 1 |
| Evidencia: matriz fuente → transformación → destino → consumidor → control | Informe §6 |
| Evidencia: reglas mínimas de calidad y gobierno | Informe §7.1 (DQ-01–DQ-11) y §7.2–§7.5 |

## Regenerar

```text
python -X utf8 -B documentos/proyecto/generar_semana11.py
```

El script se niega a sobrescribir un PDF ya publicado: para cambios, crear una versión nueva (v0.2) en otra carpeta.

## Límites

Diseño conceptual. No existe almacén analítico, índice documental, catálogo ni pipeline desplegado; volúmenes, esquema real del ERP y plazos legales de conservación son ND. DQ-01–DQ-05 corresponden a reglas ya probadas en la POC-02 con datos sintéticos; DQ-06–DQ-11 son propuestas. El equipo debe revisar el borrador y registrar sus aportes antes de presentar.
