# Semana 9 · Decisiones y contribuciones · v0.1

Decisiones propuestas el 11/12/2026, pendientes de revisión humana. No sustituyen las ADR históricas.

| ID | Decisión y alternativa | Motivo / evidencia | Rol para validar |
|---|---|---|---|
| S09-D01 | Promover el mismo artefacto por digest; alternativa: reconstruir por entorno | Permite vincular pruebas y despliegue a los mismos bytes; ADR-06 y SLSA | Operaciones |
| S09-D02 | Probar SBOM por artefacto y verificación de provenance; alternativa: inventario manual | Ayuda a relacionar componentes y origen con la versión liberada, a cambio de mantener evidencias y confianza del constructor; CycloneDX, SLSA y demo S9 | Responsable de CI |
| S09-D03 | Mantener revisión independiente y excepciones temporales; alternativa: autorizar por el autor | Permite atribuir responsabilidades y revisar decisiones de riesgo; SSDF y matriz S9 | Seguridad / Operaciones |
| S09-D04 | Mantener T9 en Adoptar para controles mínimos; alternativa: adoptar plataforma completa | ADR-06 favorece pruebas, revisión y logs desde el piloto. Dotación e infraestructura siguen sin confirmar | Equipo del proyecto |

## Contribuciones y revisión

| Autor | Fecha | Actividad | Evidencia |
|---|---|---|---|
| Asistente de IA (OpenCode) | 11/12/2026 | Elaboración del borrador, diagrama, demostración SBOM e insumos de exposición | [Índice S9](../../entregas/semana-09/README.md) |

Los aportes, correcciones y la aprobación de los integrantes se registran cuando ocurran, con autor, fecha, actividad y enlace verificable. La revisión humana del informe, diagrama, fuentes y criterios del caso sigue pendiente.
