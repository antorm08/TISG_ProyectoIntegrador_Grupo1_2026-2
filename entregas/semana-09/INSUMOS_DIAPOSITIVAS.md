# Semana 9 · Insumos para diapositivas técnicas

Grupo 1 · Tendencias en Ingeniería de Software y Gestión · v0.1 · 11/12/2026. Guion de 7 diapositivas; los textos en «decir» son notas para exponer.

| # | Título y texto para colocar | Recurso visual | Decir |
|---|---|---|---|
| 1 | **Del commit a un lote confiable.** ERP CodeIgniter/MySQL → validación → almacén analítico. Caso: retener el lote cuando una partida incumple la unidad acordada. | Tres bloques; marcar la validación antes de publicar. | «El cambio es pequeño: evita que data incompatible llegue a los reportes. El reto es saber qué código validó el lote y cómo recuperarnos si falla». |
| 2 | **DevSecOps: controles que bloquean a tiempo.** G1: SAST, SCA, secretos y revisión. G2: artefacto con digest y SBOM. G3: lote sintético y DAST web si aplica. G4: promoción aprobada por digest. | [Pipeline PNG](../../arquitectura/semana-09/pipeline-devsecops.png) o [SVG editable](../../arquitectura/semana-09/pipeline-devsecops.svg). | «SAST mira código, SCA mira dependencias y DAST mira el comportamiento de la web en ejecución. Para el batch, la prueba clave verifica la publicación, retención y el reintento. IaC se revisa si se usa». |
| 3 | **Cadena de suministro verificable.** SBOM = qué incluye; provenance = cómo y desde dónde se produjo; VEX = si un aviso afecta a esa versión. | Tres columnas y una línea inferior: commit → CI → digest → despliegue. | «El hash permite comparar los bytes promovidos. La atestación verificable aporta la identidad del constructor y del origen. VEX comunica un análisis de afectación documentado». |
| 4 | **Demo: inventario directo y transitivo.** `grupo1/demo-s09 → validador-unidades 1.2.0 → catalogo-unidades 2.0.0`. | Extracto del [JSON generado](../../poc/POC-03-devsecops-sbom/sbom-demo.cdx.json): `specVersion`, `components` y `dependencies`. Rotular «Ejemplo académico sintético». | «El JSON se generó desde un lock de ejemplo y pasó la validación contra CycloneDX 1.7. Prueba la generación y el formato del inventario; no mide el ERP ni detecta vulnerabilidades». |
| 5 | **Quién puede detener o autorizar una versión.** Autor propone → revisor independiente aprueba el PR → QA y Costos verifican → Operaciones autoriza producción. Excepción con control compensatorio y vencimiento. | Diagrama breve de roles o cuatro columnas. | «Los secretos confirmados y los fallos de integridad se corrigen antes de avanzar. Un hallazgo elegible requiere evidencia y aprobación registrada para una excepción temporal». |
| 6 | **Producción: detectar, recuperar y medir.** Alertas del ERP y lotes; pausa y reversión por versión; conciliación de datos. Métricas: tiempo de remediación, cobertura SBOM, tiempo de entrega y tasa de cambios fallidos. | Dos columnas: respuesta operativa / indicadores. | «Volver al binario anterior no arregla lo ya publicado. Se pausa el lote, se reconcilia por identificador y se valida con Costos. Las líneas base aún deben medirse». |
| 7 | **Decisión de adopción.** Adoptar revisión y controles mínimos; probar SBOM y provenance; evaluar VEX según avisos. Criterio: reconstruir una promoción por digest y verificar recuperación. | Tres tarjetas: Adoptar / Probar / Evaluar. | «El caso necesita trazabilidad y recuperación con la menor complejidad operativa razonable. La decisión se valida antes de escalar al Hito II». |

**Fuentes breves para los pies:** NIST SSDF (2022), CycloneDX, SLSA v1.2, CISA VEX (2023) y DORA (2026). [Referencias completas](../../documentos/proyecto/Semana9_DevSecOps_v0.1.md#8-referencias).

## Preguntas para la defensa

- **¿Por qué no basta ejecutar SCA?** SCA busca avisos conocidos en dependencias; hace falta revisión de código, pruebas del flujo, integridad del artefacto y seguimiento tras el despliegue.
- **¿Qué pasa si el digest del artefacto difiere en producción?** G4 detiene la promoción. Un artefacto distinto debe pasar de nuevo por construcción y verificación, no heredarlas.
- **¿Para qué DAST si la regla corre por lotes?** DAST se aplica si cambia una superficie web. El lote se cubre con pruebas de integración y recuperación, dejando constancia de cualquier N/A.
- **¿Qué afirma la demostración?** Que el generador produce un SBOM esquemáticamente válido y representa el grafo del ejemplo. Los hallazgos y métricas del ERP quedan sin medir.
