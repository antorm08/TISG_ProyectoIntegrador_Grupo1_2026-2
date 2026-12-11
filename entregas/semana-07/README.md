# Semana 7 — Arquitectura técnica · paquete BORRADOR, NO entrega aprobada

**BORRADOR v0.1 · 13/11/2026 · PENDIENTE DE VALIDACIÓN HUMANA.**
La guía pp. 14–15 requiere revisión humana antes de presentar material generado por IA.
Esta carpeta contiene el borrador interno de la Semana 7; no modifica las entregas
históricas ni el estado del Hito I.

La Semana 7 **profundiza** la arquitectura del Hito I v1.2 (S5) en vistas de contexto,
componentes, datos, integración, despliegue y seguridad, con el mayor detalle posible.
No lo sustituye y no añade tecnologías sin función definida.

- [Informe fuente Markdown](../../documentos/proyecto/Semana7_Arquitectura_Tecnica_v0.1.md).
- [PDF borrador](TISG_E01_S07_ArquitecturaTecnica_v0.1_BORRADOR.pdf).
- [DOCX editable borrador](TISG_E01_S07_ArquitecturaTecnica_v0.1_BORRADOR.docx).
- [Manifiesto del informe y exportaciones](manifiesto_v0.1.json).
- [Figuras SVG/PDF/PNG](../../arquitectura/semana-07/).
- [Verificación de fuentes](../../fuentes/semana-07/VERIFICACION_FUENTES.md).
- [Auditoría](../../evidencias/semana-07/AUDITORIA_S7_v0.1.md),
  [registro de revisión](../../evidencias/semana-07/REGISTRO_REVISION.md) y
  [checklist de revisión humana](../../evidencias/semana-07/REVISION_EQUIPO.md).

## Contenido arquitectónico

Vista de contexto y actores · topología lógica AS-IS (N1–N4, F1–F3) · modelo de datos
AS-IS · integración AS-IS · deuda técnica priorizada DT-01–DT-11 · arquitectura TO-BE
por capas y flujo por lotes · modelo analítico (hechos/dimensiones) y contrato de datos ·
integración TO-BE · despliegue y operación · seguridad y gobierno · atributos de calidad ·
decisiones ADR-01–ADR-06 con trade-offs · mapa de dependencias F-01/E-1–E-10 · roadmap
2026–2029 · riesgos y validez · referencias.

## Límites académicos

Documento **propuesto/conceptual**; no representa inventario empresarial observado ni una
implementación. Nodos lógicos, no servidores físicos. Cargas, costos, ahorro, SLA y
seguridad productiva: **NO DETERMINADOS**. No se afirman entrevistas, mediciones ni
beneficios sin evidencia. Nada de lo anterior constituye aprobación académica.

PDF y DOCX generados desde el mismo Markdown (`documentos/proyecto/generar_semana7.py`);
exportación inspeccionada estructuralmente, **no** renderizada en Word/LibreOffice por un
estudiante. Para cerrar: revisar texto, figuras, tablas y fuentes; registrar aportes
auténticos y emitir decisión humana. No hay publicador automático aprobado.
