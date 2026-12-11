# Semana 9 · DevSecOps y cadena de suministro

Tendencias en Ingeniería de Software y Gestión · Grupo 1 · Borrador v0.1 · 11/12/2026 · Pendiente de revisión humana.

## 1. Alcance y cambio de referencia

El caso conserva el ERP propio CodeIgniter/MySQL. Según el Hito I v1.2 (ADR-01/02/03/06), un lote acotado alimentaría un almacenamiento analítico separado. DT-07 y DT-08 motivan alertas y evidencia de pruebas y despliegue. La S6 aporta como antecedente un validador Python de costos y metrados; no constituye un componente desplegado.

Para esta propuesta se sigue un cambio en la validación del lote: retener un lote si contiene partidas con unidades incompatibles con el catálogo acordado por Costos. Un lote válido se publica una sola vez por identificador; uno retenido genera un registro con el motivo y no altera los datos publicados. La regla y el flujo son propuestas, no resultados de pruebas de la S9.

Versiones del ERP, infraestructura, dotación, CI actual, IaC y disponibilidad de un entorno de preproducción: no confirmadas. Se proponen roles y entornos lógicos. Se mantienen credenciales separadas por entorno y extracción de solo lectura desde MySQL. Para demostrar el inventario se usa un ejemplo PHP/Composer sintético e independiente del validador Python.

## 2. Pipeline conceptual y condiciones de avance

![Figura 1. Pipeline propuesto con gates G1–G4. Elaboración propia, 11/12/2026, v0.1.](../../arquitectura/semana-09/pipeline-devsecops.png)

1. Commit y PR (G1). Rama protegida y revisión independiente. SAST en el código afectado, SCA sobre dependencias versionadas, detección de secretos y pruebas unitarias. Si entra IaC en el alcance, validar su configuración y revisar el plan antes de aplicarla. Bloquear si una comprobación obligatoria falla, hay un secreto confirmado, un hallazgo bloqueante sin tratamiento o falta la aprobación.
2. Construcción (G2). Tras integrar, repetir las comprobaciones aplicables sobre el commit final. Construir en un ejecutor sin credenciales productivas y con herramientas fijadas por versión; guardar artefacto, digest SHA-256, SBOM y ejecución CI en un almacén con permisos de escritura restringidos. Bloquear si falta evidencia requerida o el digest no concuerda. Con provenance habilitada, exigir una atestación verificable del constructor autorizado.
3. Preproducción (G3). Promover el mismo artefacto por digest, con configuración y datos sintéticos del entorno. Validar lote correcto, lote incompatible, reintento sin duplicación y recuperación. Aplicar DAST a la superficie web autorizada del ERP si ese cambio la afecta; el proceso batch se valida con pruebas de integración. Registrar la justificación cuando DAST o IaC no apliquen.
4. Producción (G4). Operaciones verifica las evidencias y autoriza la promoción por digest sin recompilar. Registrar versión, aprobador, hora y estado. Liberar las credenciales de despliegue únicamente al trabajo autorizado para ese entorno. Verificar la salud del ERP y del proceso por lotes postdespliegue.
5. Operación. Alertar por errores de carga, lotes retenidos fuera de lo esperado y fallos de salud. Reevaluar los SBOM activos frente a nuevas alertas de dependencias. Si el cambio publica un lote inválido o impide procesar uno válido, pausar el proceso y regresar al artefacto anterior compatible. Si hubo escrituras, preservar trazas, reconciliar por lote y validar el estado con Costos antes de reanudar; revertir el binario por sí solo no corrige datos ya publicados.

## 3. Matriz de controles y evidencia

| Control | Objetivo | Etapa | Responsable propuesto | Evidencia esperada |
|---|---|---|---|---|
| Revisión y pruebas | Evitar cambios no aprobados y regresiones de la regla | PR · G1 | Revisor técnico | Aprobación ligada al commit y reporte |
| SAST | Detectar patrones inseguros en PHP o Python según cambie el código | PR · G1 | Desarrollo y revisor | Informe CI y resolución |
| SCA | Detectar dependencias con avisos conocidos | PR y construcción · G1/G2 | Desarrollo | Informe por versión y lockfile |
| Escaneo de secretos | Evitar publicar credenciales en código o configuración | PR · G1 | Revisor técnico | Estado del control sin valores sensibles |
| Validación de IaC | Detectar configuración insegura o cambios no aprobados | PR / preproducción · G1/G3, si aplica | Operaciones | Revisión del plan o justificación de N/A |
| SBOM y digest | Identificar componentes del artefacto y verificar identidad | Construcción · G2 | Responsable de CI | SBOM, digest y ejecución |
| Provenance | Vincular el artefacto al origen y al constructor aceptados | G2/G4 si está habilitada | CI / Operaciones | Atestación y resultado de verificación |
| DAST | Revisar la superficie web en ejecución | Preproducción · G3, si aplica | QA autorizado | Informe, alcance o justificación de N/A |
| Integración por lotes | Evitar publicación incorrecta o duplicada | Preproducción · G3 | QA / Costos | Resultados con datos sintéticos por escenario |
| Promoción y salud | Identificar lo desplegado y detectar impacto operativo | Producción · G4 y operación | Operaciones | Aprobación, registro de despliegue y alerta |
| Seguimiento de dependencias | Identificar avisos posteriores para versiones activas | Operación | Responsable de seguridad | Hallazgo vinculado a versión y ticket |

## 4. Inventario, origen y afectación

SBOM (CycloneDX): inventario versionado de componentes y relaciones. En el piloto se genera al construir y queda asociado por registro al digest del artefacto. El inventario del paquete PHP no sustituye el del lote Python o el de imágenes base si forman parte de otras unidades desplegables. El ejemplo de la S9 contiene dos bibliotecas ficticias, una directa y otra transitiva, derivadas de un lock sintético; se genera localmente con Python. No hubo instalación de dependencias, escaneo del ERP ni despliegue. Véase `poc/POC-03-devsecops-sbom/README.md`.

Provenance (SLSA): evidencia verificable de qué constructor, entrada y proceso produjeron un artefacto. En el piloto se propone probarla para versiones que pasan de preproducción a producción: validar que el firmante y constructor estén autorizados, que el origen corresponda al commit aprobado y que el digest sea el del artefacto. El registro de hash por sí solo no prueba el origen. No se declara cumplimiento de un nivel SLSA.

VEX (CISA): declaración de afectación de una vulnerabilidad para un producto y versión concretos. Usarlo si hay un aviso relevante que requiere comunicar si la versión está afectada, corregida, no afectada o sigue bajo investigación. «No afectada» requiere justificación y evidencia revisable; incertidumbre queda bajo investigación. VEX no sustituye al SBOM ni equivale a aprobar una excepción.

## 5. Aprobaciones, hallazgos y excepciones

El autor prepara el cambio; otro integrante con rol de revisor técnico aprueba el PR. Costos valida el resultado funcional de la regla en preproducción. Operaciones autoriza producción con evidencia de G1–G3 y no puede ser el autor del cambio. Las cuentas y acciones quedan auditadas; la automatización no puede concederse a sí misma una excepción. Si no hay un aprobador independiente disponible, se mantiene el cambio en preproducción.

Flujo: registrar hallazgo con componente y versión → evaluar severidad, exposición e impacto → asignar titular y plazo → corregir y repetir controles → cerrar con evidencia. La política piloto propuesta bloquea secretos confirmados, fallos de integridad del artefacto y hallazgos altos/críticos confirmados y aplicables sin excepción vigente. Los problemas de secretos o integridad se corrigen antes de avanzar; para un secreto comprometido también se solicita revocación o rotación. Si falta decidir si un hallazgo alto/crítico aplica, se retiene la promoción hasta resolverlo.

Para un hallazgo elegible, el responsable de seguridad y el dueño del servicio revisan la excepción con riesgo, versión exacta, control compensatorio, responsable y vencimiento; Operaciones conserva la aprobación en el despliegue. Vencida, vuelve a bloquear la promoción de esa versión y el riesgo de cualquier instancia activa se reevalúa. Ejemplo hipotético: para una dependencia afectada sin parche, retener producción o aprobar temporalmente con una mitigación verificable y fecha para reevaluar. No es un hallazgo del ERP.

## 6. Métricas del piloto

| Indicador | Cálculo y unidad | Fuente y responsable |
|---|---|---|
| Tiempo de remediación | Mediana de horas desde confirmación hasta verificación de cierre, por severidad | Tickets y reruns CI · Seguridad |
| Cobertura SBOM | Versiones productivas únicas con SBOM asociado al digest / versiones únicas promovidas × 100 | Almacén y registro de despliegue · CI |
| Tiempo de entrega | Mediana de horas desde commit integrado hasta primer despliegue productivo que lo contiene | Git y registro de despliegue · CI |
| Tasa de cambios fallidos | Despliegues productivos que exigieron intervención inmediata / despliegues productivos × 100 | Despliegues e incidentes · Operaciones |

Revisión mensual durante el piloto, con volumen de muestra visible. Indicador sin observaciones o sin denominador se informa como «no disponible», no como cero. Sin línea base medida; las dos métricas de entrega se inspiran en Harvey (2026).

## 7. Decisión tecnológica e Impact Canvas

Se mantiene T9 (DevSecOps/SSDF) en Adoptar para revisión, protección de cambios y controles mínimos. Probar generación SBOM y verificación de procedencia integrada al piloto; evaluar VEX cuando un aviso requiera comunicar afectación. Alternativa manual: menor puesta en marcha, mayor dependencia de registros dispersos. Un stack completo de plataforma incrementaría la operación antes de conocer dotación y carga. Validar en piloto: poder reconstruir una promoción por digest, demostrar bloqueo ante evidencia ausente y documentar recuperación antes de escalar al Hito II.

| Dimensión | Impacto y condición |
|---|---|
| Valor | Reducir riesgo de publicar lotes incorrectos; comprobar cobertura y recuperación antes de prometer beneficios |
| Arquitectura | Repositorio protegido, artefactos identificados por digest y destino analítico separado |
| Personas | Autor, revisor, Costos y Operaciones con capacitación y aprobaciones registradas |
| Seguridad | Revisión temprana, mínimo privilegio, monitoreo y control de dependencias tras publicar |
| Economía | Medir minutos de CI, revisión y almacenamiento de evidencia frente al retrabajo observado |
| Sostenibilidad | Ejecutar verificación completa al promover y controles por alcance en PR; revisar retención de artefactos |

## 8. Referencias

Cybersecurity and Infrastructure Security Agency. (2023, 21 de abril). *Minimum requirements for Vulnerability Exploitability eXchange (VEX).* https://www.cisa.gov/resources-tools/resources/minimum-requirements-vulnerability-exploitability-exchange-vex

Harvey, N. (2026, 5 de enero). *DORA’s software delivery performance metrics.* DORA. https://dora.dev/guides/dora-metrics/

OWASP Foundation. (s. f.). *CycloneDX specification overview.* https://cyclonedx.org/specification/overview/

SLSA. (s. f.). *Provenance (version 1.2).* https://slsa.dev/spec/v1.2/provenance

Souppaya, M., Scarfone, K., & Dodson, D. (2022). *Secure Software Development Framework (SSDF) version 1.1: Recommendations for mitigating the risk of software vulnerabilities* (NIST SP 800-218). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-218

Referencias internas: guía del curso, pp. 9–10; Hito I v1.2; informe S6 AI-Native SDLC y POC-02. Véase `fuentes/semana-09/VERIFICACION_FUENTES.md`.
