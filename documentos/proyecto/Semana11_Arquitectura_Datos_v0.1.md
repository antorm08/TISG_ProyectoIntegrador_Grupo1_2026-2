# Semana 11 · Arquitectura de datos y conocimiento

Tendencias en Ingeniería de Software y Gestión · Grupo 1 · Borrador v0.1 · 11/12/2026 · Pendiente de revisión humana.

Caso académico ficticio: Constructora Andina S.A.C. · Integrantes: Anthony Romani · Max Astuhuaman · Guillermo Calle · Pablo Mendoza · Docente: Mg. PMP Yamil Quiñones Nieto · Peso en el proyecto: 7 % (peso de la actividad, no calificación).

> BORRADOR — elaborado con asistencia de IA a partir de los artefactos versionados del repositorio. Diseño conceptual: no existe almacén analítico, índice documental, catálogo ni pipeline desplegado. Volúmenes, frecuencias, plazos legales de conservación e inventario físico del ERP: ND (no determinado). Nada de lo aquí escrito constituye aprobación del equipo ni de la empresa.

## 1. Alcance y punto de partida

La Semana 11 responde a una pregunta: **cómo deben organizarse los datos del caso para que soporten la analítica previsto–ejecutado, la operación del flujo por lotes, el conocimiento documental y el asistente de IA**, con gobierno y calidad incorporados desde el diseño y sin agregar componentes que el problema no justifica.

Se parte de lo ya registrado, sin modificarlo:

| Insumo | Aporte a la arquitectura de datos | Límite que se conserva |
|---|---|---|
| Hito I v1.2 (S5) | ERP propio CodeIgniter/MySQL [K]; cadena obra→partida→actividad→HH/metrado→costo→histórico; ADR-01–ADR-06; contrato E-2; DT-01–DT-11 | Modelo conceptual; claves foráneas y esquema MySQL: ND |
| S6 · POC-02 | Validador local de CSV de costos y metrados con reglas RF-01–RF-10 y diagnóstico JSON | Datos sintéticos; sin ERP ni publicación |
| S7 · Arquitectura técnica | Flujo por lotes a staging y almacén separado; esquema estrella (hechos ejecución/presupuesto, dimensiones obra/partida/tiempo) | Propuesto; MySQL analítico y Power BI Desktop son candidatos |
| S7 · LLM, RAG y guardrails | Asistente que explica diagnósticos POC-02 con un corpus documental aprobado; vector store opcional; datos sintéticos en la evaluación | Diseño; sin LLM, índice ni orquestador implementados |
| S9 · DevSecOps | Gates G1–G4, promoción por digest, SBOM; regla propuesta de retener lotes con unidades fuera del catálogo | Regla y pipeline propuestos; SBOM sintético |
| S10 · Platform/SRE | Golden Path 1 (preparar y publicar un lote), correlación por run_id/lote_id, SLI de integridad, trazabilidad y frescura | Diseño conceptual; sin telemetría ni SLO medidos |

**Nota de trazabilidad.** El documento S7 «LLM, RAG y guardrails v0.1» se subió al repositorio (commit `81d851c`) y luego se retiró de `entregas/semana-07` (commit `96da609`). Se cita su contenido como antecedente; el equipo debe decidir si se restituye en la carpeta de la semana.

Se mantiene el vocabulario del proyecto: **[K]** confirmado, **[S]** supuesto del escenario, **[P]** propuesto, **ND** no determinado.

## 2. Inventario de fuentes de datos

El inventario identifica conjuntos lógicos, no tablas MySQL observadas: el esquema real del ERP es ND y debe levantarse con TI antes de cualquier extracción (ADR-01).

| ID | Fuente | Origen | Datos clave | Uso previsto | Estado |
|---|---|---|---|---|---|
| DS-01 | Maestro de obras | ERP · MySQL | obra_id, nombre interno, estado, tipo, fechas | Dimensión obra; filtro de acceso | [S] módulo conceptual |
| DS-02 | Partidas por obra | ERP · MySQL | obra_id+partida_id, descripción, unidad, categoría | Dimensión partida; comparabilidad | [S]; clave compuesta (S7) |
| DS-03 | Actividades | ERP · MySQL | actividad_id, partida, fecha/periodo | Desagregación del trabajo | [S] |
| DS-04 | Tareo / horas-hombre | ERP · MySQL | trabajador, fecha, actividad, horas | HH agregadas por partida y periodo | [S]; contiene datos personales |
| DS-05 | Metrados | ERP · MySQL | actividad, fecha, cantidad, unidad | Producción ejecutada; rendimientos | [S] |
| DS-06 | Compras y abastecimiento | ERP · MySQL | material, cantidad, costo, obra/partida, proveedor | Costo ejecutado de materiales | [S] |
| DS-07 | Presupuesto | ERP · MySQL | obra, partida, cantidad y costo previstos, versión | Hecho presupuesto; previsto–ejecutado | [S]; versión de presupuesto ND |
| DS-08 | Planillas de Costos | Exportación manual (N4) | consolidados y conciliaciones | Solo conciliación del piloto | [S-23]; no será fuente de verdad |
| DS-09 | Catálogo de unidades y equivalencias | Costos (nuevo) | unidad, descripción, factor de conversión aprobado | Regla de unidades (S9); dimensión unidad | [P]; no existe aún |
| DS-10 | Contrato de datos y diccionario | Repositorio Git | IDs, unidades, grano, permisos, definiciones | Validación, catálogo y corpus RAG | [P] E-2 pendiente |
| DS-11 | Diagnósticos de validación | POC-02 / pipeline | lote, archivo, fila, campo, código, mensaje | Cuarentena, corrección y asistente | [K] en POC-02 sintética |
| DS-12 | Telemetría y evidencia de release | Pipeline (S9/S10) | run_id, lote_id, versión, digest, duración, estado | Linaje, SLI y auditoría | [P] |
| DS-13 | Corpus documental aprobado | Repositorio Git | contrato POC-02, RF-01–RF-10, glosario, procedimientos | Recuperación del asistente RAG | [P] (S7) |
| DS-14 | Registro de consultas del asistente | Asistente RAG | consulta, rol, fuentes usadas, revisión humana | Auditoría y evaluación | [P] (S7 §7.5) |

**Fuera de alcance.** Venta, facturación, planilla de remuneraciones, comprobantes electrónicos (SUNAT/OSE), banca y datos de clientes: no se integran ni se duplican (restricción del TO-BE de S7). Volumen, crecimiento y frecuencia de actualización de cada fuente: ND; se miden en el piloto antes de dimensionar.

## 3. Clasificación por criticidad y sensibilidad

Se combinan dos ejes. **Sensibilidad** (confidencialidad): Interna, Confidencial y Restringida. **Criticidad**: impacto en decisiones económicas si el dato es incorrecto, incompleto o no está disponible (Alta, Media o Baja). El criterio se inspira en la categorización por impacto de FIPS 199 (NIST, 2004), sin pretender su aplicación formal. El tareo contiene datos personales de trabajadores, por lo que su tratamiento se rige por la Ley N.° 29733 y su reglamento vigente (Decreto Supremo N.° 016-2024-JUS); la conformidad legal debe confirmarla un responsable de la empresa.

| ID | Sensibilidad | Criticidad | Datos personales | Dueño (negocio) | Custodio técnico | Tratamiento en la zona analítica |
|---|---|---|---|---|---|---|
| DS-01 | Interna | Media | No | Gerencia de Obras | TI | Se publica como dimensión |
| DS-02 | Interna | Alta | No | Costos | TI | Se publica con unidad homologada |
| DS-03 | Interna | Media | No | Obra | TI | Se usa para agregar; no se publica en v1 |
| DS-04 | Restringida | Alta | Sí | Obra / RR. HH. | TI | Solo HH agregadas; sin identidad del trabajador |
| DS-05 | Interna | Alta | No | Obra | TI | Se agrega por obra·partida·periodo |
| DS-06 | Confidencial | Alta | Posible (proveedor persona natural) | Logística | TI | Costo por partida; sin identificar proveedor en v1 |
| DS-07 | Confidencial | Alta | No | Costos | TI | Hecho presupuesto con versión |
| DS-08 | Confidencial | Media | Posible | Costos | Costos | No se carga; solo conciliación |
| DS-09 | Interna | Alta | No | Costos | TI | Dato de referencia versionado |
| DS-10 | Interna | Alta | No | Costos | Mantenedor Git | Documento versionado |
| DS-11 | Confidencial | Media | No (si se respeta RF-08) | Costos | Operaciones | Cuarentena con acceso por rol |
| DS-12 | Interna | Media | No | Operaciones | Operaciones | Sin credenciales ni datos de negocio en claro |
| DS-13 | Interna | Media | No | Costos | Mantenedor Git | Solo versión aprobada se indexa |
| DS-14 | Confidencial | Baja | Sí (usuario) | Seguridad TI | TI | Mínimo necesario; retención limitada |

**Roles.** El *dueño* responde por el significado, la calidad aceptable y quién puede usar el dato. El *custodio técnico* opera el almacenamiento, los permisos y las copias. El rol de *custodio de datos de Costos* definido en E-2 actúa como responsable de definiciones: aprueba unidades, granularidad y cambios del contrato (DAMA International, 2017). Son roles propuestos, no asignaciones a personas confirmadas. Las credenciales y secretos no son una fuente de datos: nunca entran al pipeline, al índice documental ni a los registros (S9).

## 4. Arquitectura objetivo de datos

![Figura 1. Arquitectura objetivo de datos y conocimiento. Elaboración propia, Grupo 1, S11, v0.1, 11/12/2026.](../../arquitectura/semana-11/figura-01-arquitectura-de-datos.png)

### 4.1 Zonas y responsabilidades

La arquitectura separa la operación (ERP) de la explotación analítica y documental, como fijaron ADR-02 y S7. Se organiza en zonas con propósito y controles distintos:

| Zona | Contenido | Propósito | Control principal | Estado |
|---|---|---|---|---|
| Fuente | ERP CodeIgniter/MySQL | Registro operacional | Cuenta de solo lectura y vistas aprobadas; no exponer MySQL | [K] stack · [P] acceso |
| Aterrizaje | Extracto inmutable por lote + manifiesto (hash, corte, origen) | Reproducir y conciliar | Escritura solo del extractor; acceso TI | [P] |
| Cuarentena | Lotes retenidos + diagnóstico JSON | Corregir sin contaminar lo publicado | Acceso Costos/Operaciones; plazo de resolución | [P] |
| Staging validado | Datos que pasaron DQ, seudonimizados y homologados | Preparar la carga | Sin identidades de trabajadores | [P] |
| Almacén analítico | Hechos, dimensiones y tablas de control (§4.3) | Fuente única para el tablero | Publicación idempotente por lote_id | [P] MySQL analítico candidato |
| Consumo | Tablero previsto–ejecutado, consultas de Costos | Decisión con revisión humana | Acceso por rol y por obra (RLS) | [P] Power BI Desktop candidato |
| Conocimiento | Corpus aprobado + índice documental | Explicaciones del asistente RAG | Solo documentos aprobados y versionados | [P] (S7) |

### 4.2 Decisión por tipo de componente

La guía pide elegir entre warehouse, lakehouse, streaming, productos de datos, capacidades vectoriales u otras opciones según la necesidad. La decisión se toma con lo que se sabe del caso: una sola fuente transaccional, datos estructurados, decisiones de presupuesto que no exigen tiempo real y un equipo de TI de tamaño ND.

| Opción | Decisión | Justificación en el caso | Condición para revisar |
|---|---|---|---|
| Data mart dimensional (warehouse acotado) | **Adoptar** como destino del piloto | Datos estructurados y preguntas conocidas (previsto–ejecutado por obra/partida/periodo); el modelo estrella las responde con bajo costo operativo (Kimball & Ross, 2013) | Si aparecen dominios o consultas que el modelo no cubre |
| Producto de datos «Control económico de obra» | **Adoptar** el concepto, no una plataforma | Dar al conjunto publicado un dueño, contrato, calidad declarada y SLO (S10) | Al existir un segundo dominio consumidor |
| Lakehouse / data lake | **No adoptar** | Útil para datos semiestructurados o a gran escala junto con ML (Armbrust et al., 2021); aquí la fuente es relacional y el volumen es ND | Volumen o variedad que el almacén relacional no soporte |
| Streaming / CDC / eventos | **No adoptar** (T8 sigue en Evaluar) | Presupuestar y controlar no exige latencia de segundos; el lote preserva la carga del ERP (ADR-02) | Requisito de negocio de frescura intradía verificado |
| Índice vectorial | **No adoptar al inicio**; búsqueda textual o híbrida | El corpus inicial es pequeño (contrato, reglas, glosario); S7 ya lo dejó opcional | Si la evaluación S7 muestra baja precisión de recuperación con búsqueda textual |
| Herramienta de catálogo | **No adoptar**; catálogo en Markdown/YAML versionado | Pocos conjuntos y un solo equipo; S10 ya usa el repositorio como catálogo | Si el catálogo manual deja de mantenerse al día |
| Orquestador (Airflow) y dbt | **Condicionados** (igual que S7/S10) | Script y programador aprobados bastan para pocos pasos | Dependencias, reintentos o modelos que no se puedan gobernar a mano |
| Réplica de la base | **Condicionada** (ADR-02) | Solo si no existe ventana segura de extracción | Medición de impacto en el ERP |

### 4.3 Modelo analítico v0.2

Se mantiene el esquema estrella de S7 y se añaden los elementos que exigen la calidad y el linaje. Los nombres son propuestos.

![Figura 2. Modelo analítico v0.2 con dimensión de unidad y tablas de control. Elaboración propia, Grupo 1, S11, v0.1, 11/12/2026.](../../arquitectura/semana-11/figura-02-modelo-analitico-v02.png)

| Tabla | Tipo | Grano | Cambio respecto de S7 |
|---|---|---|---|
| `hecho_ejecucion` | Hecho | obra · partida · periodo | Añade `lote_id` y `unidad_id`; HH solo agregadas |
| `hecho_presupuesto` | Hecho | obra · partida · periodo · versión de presupuesto | Añade `version_presupuesto`, `unidad_id` y `lote_id` |
| `dim_obra`, `dim_partida`, `dim_tiempo` | Dimensión | obra / partida / periodo | Sin cambio |
| `dim_unidad` | Dimensión de referencia | unidad | Nueva: catálogo DS-09 aprobado por Costos |
| `ctl_lote` | Control | lote | Nueva: origen, corte, hash, versión de reglas, run_id, digest, estado, conteos |
| `ctl_incidencia` | Control | lote · regla | Nueva: incidencias DQ por regla y severidad, sin datos personales |

La identidad del trabajador no llega al almacén: el tareo se agrega en staging y solo se publican horas por obra·partida·periodo. Si en el futuro hiciera falta analizar cuadrillas, se evaluaría primero el propósito y se seudonimizaría con una clave gestionada fuera del almacén.

## 5. Flujo de datos desde el origen hasta el consumo

![Figura 3. Flujo de datos, puntos de control y linaje por lote. Elaboración propia, Grupo 1, S11, v0.1, 11/12/2026.](../../arquitectura/semana-11/figura-03-flujo-y-linaje.png)

El flujo es el Golden Path 1 de S10 visto desde los datos. Cada paso agrega información de linaje y termina en un estado explícito del lote.

| Paso | Qué ocurre | Identificadores y evidencia | Estado del lote |
|---|---|---|---|
| 1. Solicitar | El dueño aprueba propósito, dominio, periodo y versión del contrato | lote_id, versión del contrato E-2 | SOLICITADO |
| 2. Extraer | Lectura acotada por vistas aprobadas (piloto: CSV sintético) | run_id, corte de origen, hash SHA-256 del extracto | EXTRAÍDO |
| 3. Validar | Reglas DQ-01–DQ-11 (§7.1) con el validador versionado | versión de reglas, digest del validador (S9), diagnóstico JSON | VALIDADO o RETENIDO |
| 4. Retener (si falla) | El lote pasa a cuarentena; Costos corrige en la fuente autorizada | código de regla, filas afectadas | RETENIDO → reintento con el mismo lote_id |
| 5. Transformar | Homologar unidades, seudonimizar/agregar HH, asignar costos a partida | versión del código de transformación | TRANSFORMADO |
| 6. Publicar | Carga idempotente al almacén; conciliación de conteos y totales | filas por lote_id, totales conciliados, registro en `ctl_lote` | PUBLICADO |
| 7. Consumir | Tablero previsto–ejecutado; Costos revisa antes de decidir | versión del tablero, fecha de datos visible | CONSUMIDO |

**Flujo de conocimiento.** En paralelo, los documentos aprobados (DS-10, DS-13) se versionan en Git, se fragmentan y se indexan. El asistente RAG de S7 recupera fragmentos y lee el diagnóstico JSON (DS-11) del lote que el usuario puede ver. **El asistente no consulta el ERP ni el almacén de costos** en esta etapa: explica incidencias, no calcula cifras (S7, riesgos R-03 y R-08).

## 6. Matriz fuente → transformación → destino → consumidor → control

| Fuente | Transformación | Destino | Consumidor | Control |
|---|---|---|---|---|
| DS-01 Obras | Normalizar IDs y estados | `dim_obra` | Tablero (Costos, Obra, Gerencia) | DQ-02; conteo conciliado; RLS por obra |
| DS-02 Partidas | Clave compuesta obra+partida; unidad mapeada a DS-09 | `dim_partida` | Tablero; regla de unidades | DQ-02, DQ-04, DQ-06; cambios aprobados por Costos |
| DS-05 Metrados | Agregar por obra·partida·periodo; convertir unidad solo con factor aprobado | `hecho_ejecucion.metrado` | Costos (rendimientos, previsto–ejecutado) | DQ-03, DQ-05, DQ-06, DQ-07 |
| DS-04 Tareo | Eliminar identidad en staging; sumar HH por obra·partida·periodo | `hecho_ejecucion.hh` | Costos (HH por unidad) | DQ-09; staging restringido y borrado tras agregar |
| DS-06 Compras | Asignar costo a obra/partida; moneda única; excluir proveedor | `hecho_ejecucion.costo` | Costos, Gerencia | DQ-03, DQ-07; regla contra doble conteo |
| DS-07 Presupuesto | Identificar versión vigente; mismo grano que ejecución | `hecho_presupuesto` | Tablero previsto–ejecutado | DQ-04, DQ-07; versión visible en el tablero |
| DS-09 Unidades | Versionar como dato de referencia | `dim_unidad` y validador | Validación DQ-06; tablero | Cambio por PR con aprobación de Costos |
| DS-11 Diagnósticos | Ninguna (JSON del validador) | Cuarentena y `ctl_incidencia` | Costos (corrección); asistente RAG | RF-08 sin rutas ni datos sensibles; acceso por rol |
| DS-12 Telemetría | Logs estructurados con run_id/lote_id | `ctl_lote` y tablero operativo | Operaciones (rol SRE) | SLI S10; sin credenciales ni datos personales |
| DS-10/13 Documentos | Fragmentar e indexar versión aprobada | Índice documental | Asistente RAG (S7) | Solo aprobados; fragmento→documento→versión; reindexar al cambiar |
| DS-14 Consultas | Minimizar campos | Registro de auditoría | Seguridad TI; evaluación S7 | Retención limitada; sin contenido económico innecesario |
| DS-08 Planillas | No se cargan | — | Conciliación del piloto | No es fuente de verdad; retiro gradual |

## 7. Controles de calidad, catálogo, linaje, retención y acceso

### 7.1 Reglas mínimas de calidad

Las dimensiones siguen el modelo de calidad de datos de ISO/IEC 25012:2008 (exactitud, completitud, consistencia, credibilidad, actualidad, cumplimiento, confidencialidad y trazabilidad, entre otras). Una regla **bloqueante** retiene el lote; una regla de **advertencia** publica el lote pero exige revisión. Ninguna regla corrige datos de forma automática.

| ID | Dimensión | Regla | Base | Acción si falla | Responsable |
|---|---|---|---|---|---|
| DQ-01 | Cumplimiento | Cabeceras, codificación y estructura del archivo/vista según contrato | RF-01, RF-07 | Bloquear | TI |
| DQ-02 | Completitud | IDs no vacíos y con formato; clave obra+partida | RF-02 | Bloquear | TI / Costos |
| DQ-03 | Exactitud | Números válidos, finitos y mayores que cero en costo y cantidad | RF-03, RF-04 | Bloquear | Costos |
| DQ-04 | Consistencia | Sin claves duplicadas por lote | RF-05 | Bloquear | TI |
| DQ-05 | Consistencia | Cada clave de costos tiene metrado y viceversa | RF-06 | Bloquear | Costos / Obra |
| DQ-06 | Cumplimiento | Unidad incluida en el catálogo aprobado DS-09 | Regla S9 (no implementada) | Bloquear (retener) | Costos |
| DQ-07 | Exactitud | Conteos y totales publicados = conteos y totales del extracto | Conciliación E-4 | Bloquear publicación | TI |
| DQ-08 | Actualidad | Lote disponible dentro del plazo acordado desde el corte | SLI frescura S10 | Alertar | Operaciones |
| DQ-09 | Confidencialidad | Sin identificadores personales en staging validado ni almacén | Ley 29733 | Bloquear | TI / Seguridad |
| DQ-10 | Credibilidad | Costo por unidad fuera del rango histórico de la partida (umbral por acordar) | DT-01 | Advertir; revisión humana | Costos |
| DQ-11 | Consistencia | lote_id no publicado antes (idempotencia) | S9, S10 | Bloquear | TI |

DQ-01 a DQ-05 ya existen en la POC-02 sobre datos sintéticos. DQ-06 a DQ-11 son propuestas: se implementan y prueban en el piloto con lotes válidos, inválidos y reintentos.

### 7.2 Catálogo

Cada conjunto publicado tiene una ficha versionada en el repositorio, junto al contrato E-2. Campos mínimos: nombre y descripción; dueño y custodio; sensibilidad y criticidad; grano y campos con unidad y definición; fuentes de origen (linaje hacia atrás); reglas DQ aplicables; frecuencia esperada y SLO de frescura; retención; versión del contrato y estado (borrador, aprobado o retirado). Una ficha sin dueño o sin clasificación impide publicar el conjunto.

### 7.3 Linaje

El linaje responde a la pregunta «¿de dónde salió esta cifra del tablero?». Se construye con lo que el flujo ya genera, sin herramienta adicional:

- **Por lote:** cada fila de los hechos lleva `lote_id`; `ctl_lote` guarda origen, corte, hash del extracto, versión del contrato y de las reglas, run_id y digest del código que lo procesó (S9).
- **Por columna:** la matriz del §6 documenta qué fuente y transformación alimentan cada medida; vive en el catálogo.
- **Por documento:** cada fragmento indexado conserva el identificador y la versión del documento aprobado; el asistente cita ambos (S7).

Si se adopta un orquestador, se evaluará emitir eventos de linaje con un estándar abierto como OpenLineage, cuyo modelo de *job*, *run* y *dataset* coincide con run_id y lote_id (OpenLineage, s. f.).

### 7.4 Retención

Los plazos son propuestas para acordar con Costos, TI y el área legal o contable; los plazos legales de conservación de documentos contables y laborales son ND y no se suponen.

| Zona o registro | Regla propuesta | Motivo |
|---|---|---|
| Aterrizaje (extracto crudo) | Conservar hasta cerrar la conciliación del periodo siguiente | Reproducir y corregir sin volver a cargar el ERP |
| Cuarentena | Hasta corregir o descartar con registro del motivo | Evitar lotes olvidados |
| Staging con datos personales (tareo) | Eliminar al completar la agregación | Minimizar datos personales |
| Almacén analítico | Mientras el histórico sirva para presupuestar; revisión anual | Propósito: referencia de obras nuevas |
| Telemetría y `ctl_lote` | Plazo acotado para logs; `ctl_lote` mientras exista el lote publicado | Auditoría sin acumular detalle innecesario |
| Corpus documental | Todas las versiones en Git; solo la aprobada se indexa | Trazabilidad de respuestas |
| Registro de consultas del asistente | Plazo corto por acordar con Seguridad | Auditoría con mínimo contenido sensible |

### 7.5 Acceso

| Rol | Fuente (ERP) | Aterrizaje y cuarentena | Almacén analítico | Índice documental |
|---|---|---|---|---|
| Costos | Uso normal del ERP | Lectura de diagnósticos | Lectura completa; aprueba contrato | Consulta vía asistente |
| Obra | Uso normal del ERP | Diagnósticos de sus obras | Lectura de sus obras (RLS) | Consulta vía asistente |
| Gerencia | Uso normal del ERP | — | Lectura de agregados | — |
| TI / Operaciones | Cuenta de solo lectura del extractor | Operar y conciliar | Cargar por pipeline; sin edición manual | Indexar versiones aprobadas |
| Desarrollo | — | Solo datos sintéticos | Solo entorno de pruebas | Entorno de pruebas |
| Asistente RAG (cuenta de servicio) | Sin acceso | Diagnósticos autorizados del usuario | Sin acceso | Lectura |

Principios: mínimo privilegio, cuentas separadas por entorno (S9), ninguna persona escribe en el almacén fuera del pipeline, y revisión trimestral de accesos [P]. Si el tablero se comparte por un servicio en la nube, aplican el gateway y la RLS descritos en S7.

## 8. Centralización o descentralización

**Decisión: plataforma y almacén centralizados, responsabilidad sobre definiciones distribuida por dominio.**

Data Mesh propone descentralizar por dominios y tratar los datos como producto para superar los cuellos de botella de una plataforma central (Dehghani, 2019). Sus supuestos son varios dominios con equipos autónomos y una plataforma de autoservicio madura. En el caso hay una sola fuente transaccional, pocos dominios (Costos, Obra, Logística), un equipo de TI de tamaño ND y ninguna plataforma de datos previa (S10 desaconseja construirla ahora). Una malla distribuida añadiría coordinación y operación sin un problema que la justifique.

De Data Mesh se toman dos ideas de bajo costo: **dueño de negocio por conjunto de datos** y **producto de datos con contrato y SLO**. El almacenamiento, el pipeline y el catálogo quedan centralizados bajo TI/Operaciones. Se revisará la decisión si aparece un segundo dominio con necesidades analíticas propias y capacidad para operar su parte.

## 9. Coherencia con IA, BI, DevSecOps y plataforma

| Semana | Cómo se conecta la arquitectura de datos |
|---|---|
| S7 · RAG | El índice documental y el diagnóstico JSON son las únicas entradas del asistente; no se conecta al ERP ni al almacén de costos; cada respuesta cita documento y versión |
| S7 · BI | El almacén es la única fuente del tablero; la versión del presupuesto y la fecha de corte son visibles; RLS por obra |
| S9 · DevSecOps | El código de validación y transformación se promueve por digest; `ctl_lote` registra ese digest y vincula cada lote con el código que lo procesó |
| S10 · Plataforma | El Golden Path 1 implementa el flujo del §5; los SLI de integridad, trazabilidad y frescura se calculan desde `ctl_lote` |
| S12 · BI y FinOps | El modelo y `ctl_lote` permiten medir costo de operación por lote y uso del tablero, insumo para la semana siguiente |

## 10. Indicadores de gobierno de datos

| Indicador | Cálculo | Fuente |
|---|---|---|
| Lotes publicados sin incidencias bloqueantes | Lotes publicados al primer intento / lotes procesados × 100 | `ctl_lote` |
| Tiempo de resolución de cuarentena | Mediana de horas entre RETENIDO y PUBLICADO o DESCARTADO | `ctl_lote` |
| Cobertura de linaje | Filas de hechos con lote_id que existe en `ctl_lote` / filas totales × 100 | Almacén |
| Fichas de catálogo completas | Conjuntos publicados con ficha completa / conjuntos publicados × 100 | Repositorio |
| Revisión de accesos al día | Roles revisados en el último trimestre / roles con acceso × 100 | Registro de accesos |

No existe línea base. Si un indicador no tiene observaciones, se informa «no disponible», no cero (criterio de S9 y S10).

## 11. Decisión tecnológica e Impact Canvas

Posiciones del Radar sin cambio: T2 BI (Adoptar), T3 Gobierno y calidad de datos (Adoptar), T4 Arquitectura analítica (Probar), T6 RAG (Evaluar), T8 Eventos (Evaluar). S11 concreta T3 y T4: catálogo, reglas DQ, linaje por lote y data mart acotado. Validar en el piloto: publicar un lote sintético y reconstruir su linaje completo desde el tablero, retener uno con unidad inválida y comprobar que no quedan identidades de trabajadores en el almacén.

| Dimensión | Impacto y condición |
|---|---|
| Valor | Cifras previsto–ejecutado comparables y explicables; condicionado a que Costos apruebe el contrato y el catálogo de unidades |
| Arquitectura | Zonas separadas, data mart dimensional y tablas de control; sin lakehouse, streaming ni índice vectorial al inicio |
| Personas | Dueños y custodio de Costos con tiempo asignado para aprobar definiciones y resolver cuarentenas |
| Seguridad | Datos personales fuera del almacén, mínimo privilegio, asistente sin acceso a costos |
| Economía | Reutiliza MySQL y Git; el costo principal es el tiempo de gobierno, no licencias; medir en el piloto |
| Sostenibilidad | Retención acotada evita almacenar extractos y logs sin propósito; cargas por lote y no continuas |

## 12. Riesgos y condiciones

| Riesgo | Control antes de escalar |
|---|---|
| Esquema real del ERP distinto del modelo conceptual | Levantar el esquema con TI y ajustar el contrato E-2 antes de extraer |
| Catálogo de unidades sin dueño o sin aprobar | Sin DS-09 aprobado, DQ-06 no se activa y el piloto no avanza a datos reales |
| Reidentificación de trabajadores | Agregar en staging, borrar el detalle y probar DQ-09 con datos sintéticos |
| Gobierno percibido como burocracia | Fichas cortas, reglas mínimas y revisión en el mismo PR del cambio |
| Asistente responde con cifras no respaldadas | Sin acceso a costos; abstención sin evidencia (S7) |
| Crecimiento de componentes por moda | Cada componente condicionado exige una fricción medida y un responsable |

## 13. Conclusiones

1. Una arquitectura proporcional para el caso es un **data mart dimensional separado del ERP**, alimentado por lotes con aterrizaje, cuarentena y staging. Lakehouse, streaming e índice vectorial no se justifican con la evidencia actual.
2. **El gobierno y la calidad están en el flujo**: once reglas DQ, cinco de ellas ya probadas en la POC-02 con datos sintéticos, y una ficha de catálogo obligatoria para publicar.
3. **El linaje se apoya en identificadores que el proyecto ya definió** (lote_id, run_id, digest), sin herramienta adicional.
4. **Los datos personales no llegan a la zona analítica** y el asistente de IA trabaja solo con documentos aprobados y diagnósticos.
5. Quedan pendientes el esquema real del ERP, los volúmenes, los plazos legales de conservación y la aprobación del contrato por Costos.

## 14. Referencias

Armbrust, M., Ghodsi, A., Xin, R., & Zaharia, M. (2021). Lakehouse: A new generation of open platforms that unify data warehousing and advanced analytics. En *Proceedings of the 11th Conference on Innovative Data Systems Research (CIDR 2021)*. https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf

DAMA International. (2017). *DAMA-DMBOK: Data management body of knowledge* (2.ª ed.). Technics Publications.

Dehghani, Z. (2019, 20 de mayo). *How to move beyond a monolithic data lake to a distributed data mesh.* martinfowler.com. https://martinfowler.com/articles/data-monolith-to-mesh.html

International Organization for Standardization & International Electrotechnical Commission. (2008). *Software engineering — Software product Quality Requirements and Evaluation (SQuaRE) — Data quality model* (ISO/IEC 25012:2008). https://www.iso.org/standard/35736.html

Kimball, R., & Ross, M. (2013). *The data warehouse toolkit: The definitive guide to dimensional modeling* (3.ª ed.). Wiley.

Ley N.° 29733, Ley de Protección de Datos Personales. (2011, 3 de julio). Congreso de la República del Perú. Reglamento aprobado por Decreto Supremo N.° 016-2024-JUS (2024, 30 de noviembre). https://www.congreso.gob.pe/Docs/DGP/DIDP/files/ds_016-2024-jus.pdf

National Institute of Standards and Technology. (2004). *Standards for security categorization of federal information and information systems* (FIPS PUB 199). https://doi.org/10.6028/NIST.FIPS.199

OpenLineage. (s. f.). *Object model.* LF AI & Data Foundation. https://openlineage.io/docs/spec/object-model

Referencias internas: guía del curso, sección 11 (Semana 11); Hito I v1.2; S6 POC-02 (`poc/POC-02-ai-native-sdlc/CONTRATO.md`); S7 Arquitectura técnica v0.1 y LLM, RAG y guardrails v0.1; S9 DevSecOps v0.1; S10 Platform Engineering v1.0. Véase `fuentes/semana-11/VERIFICACION_FUENTES.md`.
