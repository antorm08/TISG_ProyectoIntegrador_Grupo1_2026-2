# Semana 11 · Decisiones y contribuciones · v0.1

Decisiones propuestas el 11/12/2026, pendientes de revisión humana. No sustituyen las ADR históricas.

| ID | Decisión y alternativa | Motivo / evidencia | Rol para validar |
|---|---|---|---|
| S11-D01 | Data mart dimensional separado del ERP; alternativas: lakehouse, consultas directas al ERP | Fuente relacional única y preguntas conocidas; ADR-02/ADR-04; Kimball y Ross (2013); Armbrust et al. (2021) | Costos / TI |
| S11-D02 | Zonas de aterrizaje, cuarentena y staging; alternativa: cargar directo al almacén | Reproducir, retener lotes inválidos sin contaminar lo publicado; S9 y GP1 de S10 | Operaciones |
| S11-D03 | Tareo solo agregado en la zona analítica; alternativa: seudonimizar y publicar detalle | Minimizar datos personales (Ley 29733); el caso no necesita identidad del trabajador | Seguridad / RR. HH. |
| S11-D04 | Catálogo y linaje con artefactos del repositorio y `ctl_lote`; alternativa: herramienta de catálogo u OpenLineage | Pocos conjuntos y un equipo; reutiliza lote_id, run_id y digest de S9/S10 | Mantenedor Git / TI |
| S11-D05 | Búsqueda textual o híbrida para el corpus RAG; alternativa: índice vectorial desde el inicio | Corpus pequeño; S7 dejó el vector store opcional | Responsable del asistente |
| S11-D06 | Plataforma central con dueños de negocio por conjunto; alternativa: Data Mesh | Pocos dominios y sin plataforma de datos previa; Dehghani (2019) | Equipo del proyecto |
| S11-D07 | Crear el catálogo de unidades DS-09 como dato de referencia aprobado por Costos | Requisito de la regla de unidades de S9 (DQ-06) y de DT-01 | Custodio de datos de Costos |

## Contribuciones y revisión

| Autor | Fecha | Actividad | Evidencia |
|---|---|---|---|
| Asistente de IA (Claude Code), a solicitud de Guillermo Calle | 11/12/2026 | Elaboración del borrador, figuras, generador PDF/DOCX e insumos de exposición | [Índice S11](../../entregas/semana-11/README.md) |

Los aportes, correcciones y la aprobación de los integrantes se registran cuando ocurran, con autor, fecha, actividad y enlace verificable. La revisión humana del informe, diagramas, fuentes y decisiones sigue pendiente.
