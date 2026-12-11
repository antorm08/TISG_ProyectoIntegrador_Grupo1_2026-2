# SEMANA 10 — PLATFORM ENGINEERING, IDP, GITOPS, SRE Y OBSERVABILIDAD

Diseño de capacidades de plataforma para el control y la planificación económica de obras

Borrador académico · Diseño conceptual · Revisión humana pendiente

## 1. Resumen ejecutivo

La Semana 10 propone una plataforma interna ligera (IDP como conjunto de capacidades, no como portal nuevo) para preparar, validar, liberar y operar procesos de datos de obra de forma repetible, segura y gobernada. Se construye sobre el ERP propio CodeIgniter/MySQL, la arquitectura por lotes del Hito I v1.2 y S7, el validador local POC-02 de S6 y los controles DevSecOps y la demostración de SBOM sintético de S9.

La decisión principal es comenzar con Git, plantillas versionadas, contrato de datos, ejecución por lotes, pruebas, registros y aprobaciones. No se recomienda construir un portal IDP, desplegar Kubernetes ni adoptar GitOps ahora: no hay evidencia de infraestructura declarativa, clúster, flota de servicios ni equipo de plataforma dedicado. La automatización especializada se incorpora solo si existe evidencia de complejidad o escala.

Diseño conceptual. No se afirma que exista una IDP desplegada, CI activo, conexión al ERP, almacén analítico operativo, telemetría empresarial o SLO medidos.

## 2. Base real del repositorio y límites

La base tecnológica confirmada por el equipo es un ERP propio desarrollado con CodeIgniter y MySQL. Sus versiones, topología física, hosting, volumen, licencias, herramientas CI, infraestructura como código y dotación de TI no están confirmados. Los nodos N1–N4 y fronteras F1–F3 de S7 son un modelo lógico, no inventario físico.

El journey se distingue entre el flujo documental/académico observable en el repositorio y el SDLC empresarial. Este último permanece NO DETERMINADO. Las fricciones empresariales se presentan como hipótesis a validar con TI, Costos y Obra.

## 3. Developer Journey actual y fricciones

El journey se reconstruye con evidencia versionada disponible; no equivale a entrevistas ni mediciones del equipo empresarial.

Fricciones prioritarias como hipótesis: (a) descubrimiento de instrucciones y contratos dispersos; (b) preparación manual del entorno; (c) validaciones no uniformes; (d) falta de ruta estándar desde lote hasta revisión de Costos; (e) evidencia de liberación y operación no centralizada. Se medirá setup, primera ejecución, retrabajo, fallos y satisfacción antes de cuantificar impacto.

## 4. Diseño conceptual de la IDP ligera

La IDP se define como una capa de autoservicio gobernado compuesta por catálogo, plantillas, repositorios, validación, controles de entrega, acceso a datos y observabilidad. No se propone construir un portal. El punto de entrada inicial será el README del repositorio y plantillas versionadas con dueños y criterios de aceptación.

Cada plantilla debe declarar dueño, versión, prerequisitos, entradas/salidas, controles obligatorios y soporte. El autoservicio no concede permisos de producción ni omite aprobación de Costos u Operaciones.

## 5. Golden Path 1 — preparar y publicar un lote analítico

Objetivo: procesar un lote autorizado de información de obra de forma repetible, sin conexión directa desde el equipo del desarrollador al MySQL productivo y sin escribir resultados en el ERP.

Si una regla falla, el lote se retiene, se registra el motivo y no altera el conjunto publicado. Se corrige en la fuente autorizada, se reintenta con el mismo identificador y se verifica que no haya duplicación. Si ya hubo escritura, se pausa, se preservan trazas, se concilia por lote y Costos valida antes de reanudar; revertir código no revierte datos.

## 6. Golden Path 2 — cambiar y liberar un componente de datos

Objetivo: que un cambio al validador, transformación o proceso de lote siga una ruta segura y auditable, alineada con S9. Es una plantilla conceptual; no se afirma CI/CD desplegado.

La demo S9 acredita que un generador local produjo un SBOM CycloneDX 1.7 válido para un proyecto Composer ficticio con dos bibliotecas sintéticas. No acredita SCA, inventario real del ERP, CI activo, provenance firmada ni despliegue.

## 7. Decisión tecnológica: GitOps, Kubernetes, serverless y alternativas

Se prioriza simplicidad operacional. Incorporar tecnología exige demostrar una fricción que la capacidad mínima no resuelva, asignar responsable, estimar costo/seguridad y definir criterio de salida.

## 8. Observabilidad, confiabilidad y modelo SRE

La observabilidad se integra al Golden Path desde el primer lote. Se empieza con telemetría ligera y correlación por run_id/lote_id; no se requiere una plataforma distribuida de trazas desde el inicio.

SLI y SLO iniciales propuestos para el piloto:

Los SLO son objetivos de diseño, no mediciones ni compromisos vigentes. Frecuencia, ventanas y tolerancia a retrasos son ND; Costos y Operaciones deben acordarlos antes de alertar por incumplimiento. Sin ejecuciones en el periodo, reportar “no disponible”, no 100 %.

## 9. Indicadores de Developer Experience y confiabilidad

Establecer línea base durante las primeras cuatro semanas de piloto, mostrando muestra y denominador. Luego acordar metas con el equipo. No se asignan porcentajes de reducción porque el repositorio no contiene línea base.

## 10. Servicios de plataforma y responsables

Son roles propuestos, no asignaciones confirmadas a personas. Se conserva segregación S9: autor distinto del revisor; Costos valida resultado funcional; Operaciones autoriza producción y no puede ser el autor.

## 11. Consolidación del Hito II: semanas 6, 7, 9 y 10

Secuencia integrada: S6 demuestra una puerta local de calidad; S7 la ubica en arquitectura analítica futura; S9 define cómo proteger cambios y artefactos; S10 convierte capacidades en rutas repetibles y observables. Ninguna semana habilita decisiones económicas autónomas ni escritura al ERP.

## 12. Riesgos, condiciones de adopción y validación

Puertas al piloto: validar documento y contrato; elegir lote sintético; designar custodio/mantenedor/revisor; ejecutar Golden Path 1 local; automatizar gates mínimos en runner autorizado; ensayar rechazo/reintento/recuperación; medir DX/SLI; decidir continuar, ajustar o detener. No se propone conexión a producción en esta entrega.

## 13. Conclusiones

La plataforma adecuada al estado actual es un conjunto pequeño de capacidades integradas al repositorio y al flujo de datos, no una plataforma tecnológica de gran escala. Dos Golden Paths estandarizan el procesamiento analítico y la liberación segura de sus componentes.

Git y revisión independiente son la base. GitOps, Kubernetes y serverless no se justifican todavía por falta de evidencia sobre infraestructura, carga, servicios y capacidad de operación. La observabilidad empieza con logs, métricas y correlación por lote; la instrumentación distribuida se incorpora cuando el sistema lo requiera.

La propuesta equilibra autoservicio y gobernanza: el desarrollador ejecuta plantillas y pruebas, pero accesos, aceptación de datos y promoción conservan responsables humanos. La reducción de fricción y la confiabilidad se demostrarán con línea base, no con porcentajes supuestos.

## 14. Referencias y fuentes del repositorio

Las decisiones y el alcance se basan principalmente en artefactos versionados del repositorio. Las fuentes externas se mantienen en los registros de cada semana; esta entrega no presenta métricas de referencia como resultados propios.

README vigente: https://github.com/antorm08/TISG_ProyectoIntegrador_Grupo1_2026-2

Hito I v1.2: documentos/proyecto/Semana5_Hito_I_v1.2.md

Semana 6 v0.2: documentos/proyecto/Semana6_AI_Native_SDLC_v0.2.md y poc/POC-02-ai-native-sdlc/

Semana 7 v0.1: documentos/proyecto/Semana7_Arquitectura_Tecnica_v0.1.md

Semana 9 v0.1: documentos/proyecto/Semana9_DevSecOps_v0.1.md

Demo SBOM S9: poc/POC-03-devsecops-sbom/README.md y sbom-demo.cdx.json

Registro S9: gestion/registros/Registro_Semana9_v0.1.md

Guía del Proyecto Integrador, pp. 9–10: entregable y evidencias mínimas de Semana 10.

Estado editorial: borrador generado con asistencia de IA. Antes de presentar, los integrantes deben revisar arquitectura, diagramas, fuentes, supuestos, SLO y responsabilidades; registrar aportes auténticos y aprobar el contenido. Generar este documento no constituye validación humana.

| Universidad | Universidad Nacional Mayor de San Marcos — FISI |
| --- | --- |
| Curso | Tendencias en Ingeniería de Software y Gestión |
| Caso | Constructora Andina S.A.C. (caso académico ficticio) |
| Equipo | Grupo 1 — 2026-2 |
| Integrantes | Anthony Romani · Max Astuhuaman · Guillermo Calle · Pablo Mendoza |
| Docente | Mg. PMP Yamil Quiñones Nieto |
| Versión / estado | Borrador v1.0 · 11/12/2026 · Pendiente de validación humana |
| Peso | Semana 10: 8 % (peso de actividad, no calificación) |

| Insumo | Aporte a S10 | Límite |
| --- | --- | --- |
| Hito I v1.2 (S5) | ERP CodeIgniter/MySQL; flujo por lotes; staging; almacén analítico separado candidato; contrato E-2; E-1–E-10; logs/recuperación E-7. | Diseño y supuestos; no implementación empresarial. |
| Semana 6 (S6) | POC-02: validador Python local para CSV sintéticos; contrato, pruebas y salidas reproducibles. | No accede al ERP ni publica lotes; no demuestra ahorro humano. |
| Semana 7 (S7) | Vistas AS-IS/TO-BE, hechos/dimensiones, extracción por lotes, SQL/Python versionado, seguridad y ADR-01–ADR-06. | Diseño conceptual; MySQL analítico y Power BI Desktop son candidatos. |
| Semana 9 (S9) | Pipeline DevSecOps conceptual G1–G4; revisión independiente; SBOM, digest y provenance; demo CycloneDX 1.7. | SBOM de lock sintético; sin SCA del ERP, CI, despliegue ni provenance verificada. |

| Etapa | Evidencia observable | Fricción / riesgo a validar |
| --- | --- | --- |
| Comprender | README, índice, documentos S5–S9, ADR, DT y registros en distintas carpetas. | Localizar versión vigente y distinguir históricos, borradores y propuestas. |
| Preparar | POC-02 Python local; scripts de generación/verificación; herramientas descritas en documentos. | Requisitos de entorno y comandos distribuidos; reproducibilidad entre equipos por comprobar. |
| Desarrollar | Código Python, CSV sintéticos, Markdown, diagramas SVG/PNG y documentos editables. | Cambios cruzados entre contrato, código, pruebas, diagramas y documentación. |
| Validar | Pruebas POC-02 y verificaciones específicas; S9 describe gates propuestos. | No se encontró evidencia versionada de un workflow CI común en los artefactos revisados; confirmar con mantenedores. |
| Liberar | Versiones, manifiestos, PDF/DOCX y revisión humana; S9 define promoción por digest. | No hay evidencia de despliegue empresarial ejecutado. |
| Operar | S7 propone estado, duración y frescura; S9 propone alertas y recuperación. | No hay métricas operativas ni SLI/SLO empresariales medidos. |

| Servicio | Capacidad | Responsable propuesto |
| --- | --- | --- |
| Catálogo y plantillas | README, contratos, diccionario, plantillas y comandos reproducibles. | Mantenedor del repositorio / TI |
| Control de versiones | Git, ramas protegidas, PR y revisión distinta del autor. | Mantenedor Git / revisor técnico |
| Validación y pruebas | POC-02 como puerta local inicial; reglas de unidades por acordar; regresión. | Desarrollo / QA / custodio de datos |
| Ejecución por lotes | Script/programador aprobado; lote_id, manifiesto, staging y reintentos idempotentes. | TI / Operaciones |
| Entrega segura | Gates G1–G4, escaneos aplicables, SBOM y digest por artefacto. | Responsable CI / Seguridad |
| Datos y permisos | Cuenta futura de solo lectura, vistas aprobadas, catálogo de unidades y granularidad. | TI / Custodio de Costos |
| Observabilidad | Logs, métricas, alertas y correlación por lote_id/run_id. | Operaciones / rol SRE |
| Consumo analítico | Almacén separado y tablero candidato; revisión humana. | Costos / BI / Gerencia |

| Paso | Acción estándar | Control / evidencia |
| --- | --- | --- |
| 1. Solicitar | Definir propósito, dueño, dominio autorizado, periodo y lote_id. | Aprobación del dueño; contrato E-2 con IDs, unidades, granularidad y permisos. |
| 2. Extraer | Piloto con CSV sintético. Futuro: solo lectura, vistas aprobadas, ventana y límite. | Credencial separada; origen y fecha; no abrir MySQL a Internet. |
| 3. Aislar | Depositar en staging separado y generar manifiesto/hash. | Separar fuente/destino; retener lo necesario para reproducir y conciliar. |
| 4. Validar | Ejecutar POC-02 y reglas del contrato: IDs, números, duplicados, relaciones y unidades. | Si falla, RETENER lote; JSON diagnóstico y código de regla. Regla de unidades S9 no está integrada ni demostrada. |
| 5. Transformar | Ejecutar SQL/Python versionado, probado e idempotente. | Versión de código/reglas; pruebas válido, inválido y reintento. |
| 6. Publicar | Cargar al almacén analítico separado solo si pasa controles y lote_id no fue publicado. | Digest/versión y conteos conciliados. No escribir en ERP. |
| 7. Consumir | Actualizar modelo/tablero candidato y entregar a Costos. | Costos valida definiciones, cifras y permisos antes de uso decisorio. |

| Etapa | Autoservicio | Gate / responsable |
| --- | --- | --- |
| Inicio | Crear rama y vincular cambio con requisito, contrato o deuda. | Mantenedor revisa alcance; no alterar históricos. |
| Pull request | Adjuntar cambio, pruebas y actualización documental. | Revisor distinto del autor aprueba; pruebas unitarias/integración. |
| Seguridad G1 | SAST, SCA y secretos según artefacto; IaC si existe. | Bloquear secretos confirmados, controles fallidos y hallazgos altos/críticos aplicables sin tratamiento. |
| Construcción G2 | Artefacto inmutable; digest SHA-256 y SBOM. | Guardar ejecución, SBOM y digest; probar provenance cuando constructor autorizado. |
| Preproducción G3 | Promover mismo digest con datos sintéticos. | Probar lote válido, unidad incompatible, duplicado/reintento, salud y recuperación; DAST si cambia superficie web. |
| Aprobación | Presentar evidencia y resultado funcional. | Costos valida regla/datos; Operaciones autoriza producción; autor no se autoaprueba. |
| Producción G4 | Promover mismo digest sin recompilar; registrar versión/hora/aprobador. | Verificar salud; alertar y pausar/revertir si procede. |
| Operación | Consultar métricas, errores, vulnerabilidades y trazas. | Seguridad sigue dependencias; Operaciones concilia lote ya publicado. |

| Capacidad | Decisión | Justificación |
| --- | --- | --- |
| Git y PR | Adoptar. | S5–S9 documentan Git, archivos versionados, decisiones y revisión. |
| CI automatizada | Adoptar gradualmente, con runner/secretos autorizados. | S9 define gates; no se demuestra CI empresarial activa. |
| GitOps | No adoptar ahora; reevaluar. | No hay clúster, manifiestos declarativos ni controlador de reconciliación documentados. Git no equivale por sí solo a GitOps. |
| Kubernetes | No adoptar. | No se evidencia flota de servicios, necesidad de orquestación ni capacidad para operar clúster. |
| Serverless | Evaluar después. | Frecuencia, volumen, nube, duración y costos son ND. |
| Contenedores | Evaluar si mejora reproducibilidad. | No son requisito; comparar con entorno Python controlado. |
| Airflow | Condicionado. | Solo si dependencias/reintentos superan script/programador aprobado. |
| dbt | Condicionado. | Solo si crece número de modelos y se necesita linaje/pruebas. |
| Prometheus/Grafana | Condicionados. | Solo ante servicios y alertas sostenidas; iniciar con logs/métricas/alerta simple. |
| Portal IDP | No construir. | Catálogo Markdown y plantillas reducen fricción con menor costo de mantenimiento. |

| Señal | Campos / indicadores | Uso |
| --- | --- | --- |
| Logs | timestamp, nivel, servicio, entorno, run_id, lote_id, versión, digest, etapa, estado, duración, filas leídas/aceptadas/rechazadas, error_code. | Auditar y reproducir; no registrar credenciales ni datos personales/financieros en claro. |
| Métricas | batch_runs_total, batch_failures_total, batches_held_total, rows_processed, validation_errors, duration_seconds, freshness_seconds, retries_total, sbom_coverage. | Detectar tendencias, retrasos y calidad. |
| Trazas | run_id/lote_id correlacionan extracción, staging, validación, transformación, publicación y tablero. | Reconstruir recorrido; añadir trace_id/span_id si hay varios servicios. |
| Alertas | Fallo, frescura vencida, incompatibilidad, duplicado, falta SBOM/digest, acceso denegado, excepción vencida. | Notificar dueño operativo y detener publicación ante riesgo de integridad. |
| Tableros | Ejecuciones, lotes retenidos, causas, duración, frescura, releases por digest y cobertura SBOM. | Visibilidad por rol para TI, Operaciones, Seguridad y Costos. |

| SLI | SLO propuesto | Medición / condición |
| --- | --- | --- |
| Integridad | 100 % de lotes publicados pasaron contrato; cero inválidos publicados. | Publicaciones aprobadas / total; probar rechazo y reintento. |
| Trazabilidad | 100 % de ejecuciones con run_id, lote_id, versión, estado y resultado. | Ejecuciones completas / total. |
| Éxito | ≥95 % de ejecuciones programadas concluyen en ventana acordada. | Éxitos en ventana / programadas; ventana acordada con Costos. |
| Frescura | ≥95 % de lotes disponibles dentro del plazo acordado desde corte de origen. | Hora de corte vs disponibilidad; plazo pendiente de negocio. |
| Release seguro | 100 % de versiones promovidas con digest y SBOM asociados. | Registro de artefacto/digest/SBOM; no es cobertura actual. |

| Dimensión | Indicador | Método inicial |
| --- | --- | --- |
| Preparación | Tiempo de setup. | Desde instrucciones hasta entorno listo y pruebas locales. |
| Arranque | Tiempo hasta primera ejecución válida. | Desde clonación/solicitud hasta primer lote sintético validado. |
| Flujo | Lead time de cambio. | Desde PR abierto hasta aprobación/promoción; separar espera. |
| Calidad | Reintentos y retrabajo. | Cambios/lotes corregidos; clasificar causa. |
| Autoservicio | Éxito del Golden Path. | Ejecuciones sin intervención extraordinaria / intentos. |
| Satisfacción | Encuesta 1–5 a desarrolladores y Costos. | Solo después de contar con participantes reales. |
| Confiabilidad | Éxito de lote, frescura, errores por regla y cambios fallidos. | Logs, métricas y registros de despliegue. |

| Servicio | Responsable principal propuesto | Aprobadores / participantes |
| --- | --- | --- |
| Catálogo, plantillas y repositorio | Mantenedor Git / TI | Desarrollo y revisor técnico |
| CI, artefactos, SBOM y digest | Responsable CI / DevSecOps | Seguridad y Operaciones |
| Contrato, diccionario y unidades | Custodio de datos de Costos | Obra, Logística y TI |
| Extracción, staging y programación | TI / Operaciones | Custodio; autorización de acceso |
| Pruebas y aceptación técnica | QA / revisor independiente | Desarrollo y mantenedor |
| Aprobación funcional | Costos | Obra y Gerencia según dominio |
| Observabilidad y respuesta | Operaciones (rol SRE) | TI, Seguridad y Costos |
| Consumo analítico y permisos | BI / TI | Costos y Gerencia |

| Semana | Aporte | Estado correcto |
| --- | --- | --- |
| S6 — AI-Native SDLC | POC-02 valida CSV sintéticos con contrato y pruebas; ejecución local y evaluación técnica posterior. | Implementación local; sin ERP, ahorro humano ni aprobación empresarial. |
| S7 — Arquitectura | Contexto, AS-IS/TO-BE, datos, lotes, staging, destino candidato, seguridad, ADR y dependencias. | Diseño conceptual; no infraestructura productiva. |
| S9 — DevSecOps | Pipeline G1–G4, controles, revisión, SBOM/digest/provenance y recuperación. | Pipeline propuesto; SBOM sintético CycloneDX validado; sin SCA/despliegue real. |
| S10 — Platform/SRE | IDP ligera, dos Golden Paths, catálogo, servicios, decisiones, observabilidad, SLI/SLO y DX. | Diseño conceptual; sin portal, CI, GitOps, Kubernetes ni telemetría desplegados. |

| Riesgo / dependencia | Control antes de escalar |
| --- | --- |
| Contrato no aprobado | Costos valida IDs, unidades, granularidad, calendario y permisos (E-2). |
| Carga al ERP | No conectar hasta aprobar cuenta de solo lectura, vistas, ventana y límite; medir impacto y detener si no es aceptable. |
| Publicación inválida/duplicada | lote_id único, idempotencia, validación previa, conciliación y recuperación ensayada. |
| Falsa confianza en SBOM | Generar inventario por unidad real; demo sintética no representa ERP ni sustituye SCA. |
| Permisos débiles | Cuentas por entorno, mínimo privilegio, revisor independiente y aprobación de Operaciones. |
| Sobreingeniería | Portal, orquestador, clúster o serverless solo con evidencia y soporte. |
| Sin línea base | Medir DX y SLI antes de prometer mejoras o disponibilidad. |

## Diagramas editables (representación Mermaid)

### Plataforma interna ligera

```mermaid
flowchart LR
 ERP[ERP CodeIgniter / MySQL] --> EX[Extracción por lotes] --> ST[Staging aislado] --> VA[Validación + transformación SQL/Python] --> DW[Almacén analítico separado] --> BI[Modelo / tablero candidato] --> CO[Costos / Gerencia: revisión humana]
 CAT[Catálogo y plantillas] -.-> EX
 GIT[Git + CI / revisión] -.-> VA
 SBOM[SBOM + digest + provenance cuando aplique] -.-> VA
 OBS[Logs, métricas y alertas] -.-> ST
 GOV[Roles, secretos y aprobaciones] -.-> EX
```

### Golden Path 1

```mermaid
flowchart LR
 A[Solicitud y aprobación] --> B[Extraer: piloto sintético / futuro solo lectura] --> C[Staging + manifiesto/hash] --> D[Validar contrato y POC-02] --> E[Transformar SQL/Python probado] --> F[Publicar en almacén separado] --> G[Tablero y revisión de Costos]
 D -->|Falla| H[Retener lote y registrar diagnóstico] --> I[Corregir fuente autorizada y reintentar mismo lote_id] --> D
```

> Nota: las figuras PNG y los documentos PDF/DOCX se adjuntan por separado. Este Markdown conserva el contenido editable y los diagramas fuente.
