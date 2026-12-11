# Arquitectura técnica

## Semana 7 · Vistas del sistema, datos y decisiones

**Universidad Nacional Mayor de San Marcos**

Facultad de Ingeniería de Sistemas e Informática
Escuela de Ingeniería de Software
Curso: Tendencias en Ingeniería de Software y Gestión

### Una arquitectura por vistas para el control y la planificación económica de obras

Caso académico ficticio: Constructora Andina S.A.C.

**Grupo 1**

Anthony Romani · Max Astuhuaman · Guillermo Calle · Pablo Mendoza

Docente: Mg. PMP Yamil Quiñones Nieto

Periodo: 2026-2 · Fecha: 13 de noviembre de 2026 · Revisión v0.1

> BORRADOR — pendiente de revisión del equipo. Peso curricular S7: no determinado
> (ND) en la guía local disponible; no calificación. Elaboración asistida por IA;
> sin aceptación humana registrada.

Este documento **profundiza** la fotografía arquitectónica del Hito I v1.2 (S5) y del
informe AI-Native SDLC v0.2 (S6) sin modificarlas. No sustituye al Hito I: lo despliega
en vistas de contexto, componentes, datos, integración, despliegue y seguridad, y
consolida las decisiones ADR-01–ADR-06, la deuda técnica DT-01–DT-11 y el mapa de
dependencias F-01/E-1–E-10 ya registrados. No se añaden tecnologías sin función
definida, no se afirman mediciones que no existen y no se sustituye la validación
humana pendiente. Toda cifra sin instrumento se declara **ND** (no determinado).

<!-- pagebreak -->

## 01 / Resumen ejecutivo

### El problema y la contribución

El ERP propio de la inmobiliaria-constructora (CodeIgniter + MySQL, stack aclarado por
el equipo) registra obras, partidas, actividades, horas-hombre, metrados, materiales y
costos, pero su historia no se explota de forma integrada para presupuestar obras nuevas
ni para comparar lo previsto con lo ejecutado. La contribución de la Semana 7 es una
**descripción arquitectónica por vistas** del estado actual y de la evolución objetivo
2026–2029, con la mayor granularidad posible y con trazabilidad explícita entre
problema, decisión y componente.

| Evidencia | Resultado y lectura correcta |
|---|---|
| Topología lógica AS-IS (N1–N4, fronteras F1–F3) | Fotografía conceptual supuesta del escenario; **no** inventario físico observado |
| Modelo de datos AS-IS (obra→partida→actividad→HH/metrado→costo→histórico) | Relaciones conceptuales y granularidad; **no** claves foráneas verificadas |
| Deuda técnica priorizada (DT-01–DT-11, P1/P2/P3) | Priorización cualitativa; pendiente de validación con responsables |
| Arquitectura TO-BE por capas y flujo por lotes | Diseño proporcional **propuesto**; no implementado ni probado en producción |
| Decisiones ADR-01–ADR-06 con alternativas y trade-offs | ≥5 decisiones justificadas con trazabilidad DT→ADR→componente |
| Mapa de dependencias (F-01, E-1–E-10) | Prerrequisitos con criterios de avance; **no** ruta crítica con duraciones |

### Qué puede y qué no puede concluirse

Puede concluirse que existe una descripción arquitectónica internamente coherente,
trazable a las decisiones y supuestos ya registrados, y que separa con claridad lo
**confirmado** (verificable en un archivo), lo **supuesto** (condición del escenario),
lo **propuesto** (diseño no implementado) y lo **ND** (desconocido). No puede concluirse
que la arquitectura esté validada por la empresa, que los componentes TO-BE estén
elegidos sobre mediciones de carga reales, ni que exista ahorro, rendimiento o
seguridad probados: esos extremos siguen sin evidencia.

> ND = no determinado, no cero ni N1. No se imputan valores donde falta instrumento.
> Tiempo de implementación, costo, ahorro y carga real del ERP: NO DETERMINADOS.

<!-- pagebreak -->

## 02 / Alcance, vocabulario y convenciones de modelado

### Niveles de afirmación

Toda la arquitectura se lee con un vocabulario controlado, ya usado en el Hito I §1:

| Nivel | Significado | Ejemplo en este documento |
|---|---|---|
| **Confirmado [K]** | Verificable en un archivo del repositorio o aclarado por el equipo | ERP propio CodeIgniter/MySQL |
| **Supuesto [S]** | Condición del escenario académico, no observación empresarial | Topología de nodos lógicos N1–N4 |
| **Propuesto [P]** | Diseño objetivo no implementado | Extracción por lotes a staging |
| **ND** | No determinado; se desconoce y no se imputa | Versión, hosting, volumen, respaldos |

### Convenciones de modelado

Las vistas siguen la práctica de descripción arquitectónica por puntos de vista
(Kruchten, 1995; ISO/IEC/IEEE 42010), adaptada a un caso académico: **no** se afirma
adopción formal de C4, UML ni ArchiMate. Los nodos son **lógicos**, no servidores
físicos; una flecha denota acceso o intercambio conceptual, no un protocolo instalado.
Cada diagrama lleva título, leyenda, fecha, versión, atribución de elaboración propia
y archivo editable además del PDF/PNG exportado (regla de diagramas del repositorio).

<!-- pagebreak -->

## 03 / Vista de contexto y actores

El sistema bajo estudio es el **ERP operativo** de la constructora, rodeado de los
roles internos que lo usan y de los terceros con los que intercambia documentos. La
frontera del sistema coincide con el control que ejerce la aplicación sobre sus datos.

| Elemento | Naturaleza | Relación con el ERP | Estado |
|---|---|---|---|
| Gerencia | Actor interno | Consulta avance, costos y desvíos | Rol del escenario [S] |
| Costos / Presupuestos | Actor interno | Consolida costos, presupuesta y controla | Rol del escenario [S] |
| Obra / Administración | Actor interno | Registra actividades, tareo y metrados | Rol del escenario [S] |
| Compras / Logística | Actor interno | Origina costos de materiales | Rol del escenario [S] |
| TI | Actor interno | Opera y mantiene el entorno | Rol del escenario [S] |
| Clientes, proveedores, banca, OSE | Terceros | Intercambio documental/comercial | Contratos/API: ND; sin acceso directo a BD |

![Figura 1. Vista de contexto y fronteras del ERP. Elaboración propia con IA, v0.1, 13/11/2026.](../../arquitectura/semana-07/figura-01-contexto-y-fronteras.png)

**Lectura correcta.** Los actores son roles funcionales del escenario, no personas
identificadas. No se afirma una API existente con SUNAT/OSE, banca o proveedores: el
intercambio es documental y su automatización es futura y condicionada.

<!-- pagebreak -->

## 04 / Vista AS-IS: topología lógica y componentes

### Nodos lógicos y fronteras

La topología AS-IS se modela como nodos lógicos mínimos (supuesto S-22), no como
inventario de servidores. Se definen tres fronteras donde cambian las garantías de
control.

| Nodo | Contenido | Acceso / responsabilidad | Estado |
|---|---|---|---|
| **N1** | Puesto/navegador y roles funcionales | Gerencia, Costos, Obra, Compras, TI | Dispositivos, red y autenticación: ND [S-22] |
| **N2** | Entorno de aplicación PHP (CodeIgniter) y módulos conceptuales | Lógica de negocio del ERP | Stack [K, S-14]; versión y controles: ND |
| **N3** | Almacenamiento lógico MySQL | Persistencia operacional e histórica | Versión, hosting, volumen, respaldo, accesos: ND [K] |
| **N4** | Área de exportación y planillas | Costos consolida CSV/documentos | Herramienta ofimática: no confirmada [S-23] |
| Terceros | Clientes, proveedores, banca, OSE | Intercambio documental/comercial | Sin contrato/API inventado |

| Frontera | Tramo | Qué se controla | Estado |
|---|---|---|---|
| **F1** | usuario–ERP | Sesión y autorización | Por validar; HTTPS propuesto, no observado |
| **F2** | aplicación–datos | Cuentas y permisos; acceso solo por aplicación | A inventariar; sin acceso directo del cliente |
| **F3** | salida de extracción | Los datos salen del perímetro operativo y pueden perder controles | [S-23] |

![Figura 2. Vista AS-IS: topología lógica, módulos y fronteras. Elaboración propia con IA, v0.1, 13/11/2026.](../../arquitectura/semana-07/figura-02-arquitectura-as-is.png)

### Módulos conceptuales del ERP

| Componente | Responsabilidad | Datos clave | Estado |
|---|---|---|---|
| Gestión de obras | Organizar obras, partidas y actividades | obra, partida, actividad | Conceptual [S] |
| Tareo | Registrar asistencia y horas de jornada | trabajador, fecha, horas | Conceptual [S] |
| Asignación de actividades | Distribuir horas entre actividades | actividad, trabajador, horas | Conceptual [S] |
| Metrados | Registrar producción/avance diario | actividad, fecha, metrado | Conceptual [S] |
| Compras y abastecimiento | Originar costos de materiales | material, cantidad, costo | Conceptual [S] |
| Resumen de producción | Consolidar esfuerzo, producción y costos | horas, metrados, ratios, costos | Conceptual [S] |
| Presupuesto | Gestionar valores previstos | obra, partidas, costos previstos | Conceptual [S] |

**Límites.** N2 y N3 pueden compartir host: no se afirma nube, dos servidores, IP,
sistema operativo, firewall ni red real. La topología y los controles de aplicación
están por levantar.

<!-- pagebreak -->

## 05 / Vista de datos AS-IS

### Cadena de lectura y granularidad

La información se encadena desde la obra hasta el histórico. Cada paso fija una
granularidad que condiciona la comparabilidad futura.

**Obra → Partida → Actividad → Tareo/Horas-hombre → Metrados/Rendimientos → Costos → Histórico**

| Relación conceptual | Cardinalidad | Detalle técnico | Precaución |
|---|---|---|---|
| Obra → Partida | 1 obra : N partidas | Código de partida puede repetirse entre obras; hace falta **ID compuesto** obra+partida | No usar el código de partida como clave global |
| Partida → Actividad | 1 partida : N actividades | La partida se desagrega en unidades de trabajo | — |
| Actividad → Tareo | N : N por periodo | HH por actividad/fecha/periodo; identidades anonimizadas | HH no es costo sin tarifa |
| Actividad → Metrado | N : N por periodo | Cantidad y unidad ejecutada por actividad/periodo | No depende del tareo |
| HH + Metrado → Rendimiento | Derivado | rendimiento = HH/unidad; productividad = cantidad/HH | Denominador cero: ND |
| Ejecución → Costos | Agregado | Materiales + mano de obra + otros componentes | Evitar doble conteo; no inventar tarifas |
| Costos + cantidades → Histórico | Agregado | costo/unidad por obra/partida/periodo | Comparabilidad antes de reutilizar |

![Figura 3. Vista de datos AS-IS: cadena, cardinalidad y granularidad. Elaboración propia con IA, v0.1, 13/11/2026.](../../arquitectura/semana-07/figura-03-modelo-de-datos-as-is.png)

**Lectura correcta.** El tareo y el metrado son **mediciones paralelas** vinculadas por
obra/partida/actividad/periodo; una no causa ni genera la otra, y no se afirma una
clave foránea física confirmada. Las relaciones son del proceso, no del esquema
MySQL observado (este último: ND).

<!-- pagebreak -->

## 06 / Integración AS-IS y flujo de información

El flujo actual es manual y dependiente de exportaciones:

**Interfaz ERP → consulta MySQL → exportación → planilla / conciliación de Costos**

| Característica | Estado AS-IS | Consecuencia arquitectónica |
|---|---|---|
| Mecanismo de integración | Exportación manual a planilla | Reproceso y discrepancias; sin contrato de datos |
| API / servicios | No confirmados | No se afirma integración con SUNAT/OSE, banca o proveedores |
| Frescura del dato | Según ciclo de exportación | Latencia entre operación y consolidación |
| Backups / recuperación | ND | Riesgo operativo sin cuantificar |
| Controles de salida (F3) | Pérdida posible al salir del perímetro | Base de la deuda DT-03/DT-05 |

<!-- pagebreak -->

## 07 / Problemas arquitectónicos y deuda técnica priorizada

La deuda se prioriza de forma cualitativa: **P1** confiabilidad/confidencialidad,
**P2** repetibilidad/operación, **P3** optimización. Se mantiene la trazabilidad
problema→decisión (ADR)→componente de respuesta.

| ID | Problema | Prioridad | Base | Decisión | Componente / respuesta |
|---|---|---|---|---|---|
| **DT-01** | Históricos no comparables | P1 | S-08 | ADR-04 | Modelo y unidades comunes |
| **DT-02** | Definiciones no acordadas | P1 | S-24 | ADR-04 | Diccionario y custodio de datos |
| **DT-03** | Extractos no reproducibles (supuesto) | P2 | H2 | ADR-02 | Extractor por lotes |
| **DT-04** | Previsto–ejecutado disperso | P1 | P-01 / H1 | ADR-04 | Hechos y dimensiones |
| **DT-05** | Posible carga sobre el ERP | P1 | Riesgo no medido | ADR-02 | Extracción acotada a destino separado |
| **DT-06** | Transformaciones sin versionar (supuesto) | P2 | DevEx ND | ADR-03 | SQL/Python en Git |
| **DT-07** | Error de carga poco visible (supuesto) | P2 | H2 | ADR-06 | Logs y alerta simple |
| **DT-08** | Pruebas/despliegue no inventariados | P2 | DevEx ND | ADR-06 | Pruebas y revisión propuestas |
| **DT-09** | Accesos económicos no inventariados | P1 | Seguridad ND | ADR-05 | Matriz de permisos |
| **DT-10** | Criterios individuales (supuesto) | P3 | Cultura ND | ADR-04 | Acuerdos y responsables |
| **DT-11** | Adopción/ahorro no medidos | P1 | H3 pendiente | ADR-05 | Línea base y piloto humano |

<!-- pagebreak -->

## 08 / Vista TO-BE: arquitectura objetivo por capas

### Principios rectores

1. Evolucionar el ERP, no reemplazarlo.
2. Priorizar calidad, trazabilidad y gobierno de datos.
3. Desacoplar la explotación analítica cuando la evidencia lo justifique.
4. Mantener la revisión humana en decisiones económicas.
5. Incorporar seguridad desde el ciclo de desarrollo (SSDF).
6. Seleccionar componentes proporcionales al volumen, valor y capacidad del equipo.
7. Probar antes de adoptar las tecnologías de mayor incertidumbre.

### Pipeline objetivo por lotes

La evolución separa la operación de la explotación analítica mediante extracción
acotada y un destino independiente, sin escribir resultados de costo de vuelta en el ERP:

**ERP CodeIgniter/MySQL → extractos autorizados por lotes → staging aislado →
validación y transformación SQL/Python versionada → almacenamiento analítico separado →
modelo / tablero → revisión de Costos**

| Capa / componente | Responsabilidad | Nota técnica | Estado |
|---|---|---|---|
| Fuente (ERP) | Datos operacionales e históricos | Cuenta de solo lectura, vistas aprobadas, lotes pequeños | [P]; medida antes de conectar |
| Extracción por lotes | Extraer sin saturar la fuente | Ventana y límite de duración; frescura diferida | ADR-02 [P] |
| Staging | Aislamiento y reconciliación | Separación de objetivos futuros | [P] |
| Validación / transformación | Reglas de calidad y cálculo | SQL/Python en Git, idempotente, con pruebas | ADR-03 [P] |
| Almacenamiento analítico | Hechos y dimensiones | MySQL analítico independiente (candidato) | [P]; candidato |
| Modelo / tablero | Indicadores previsto–ejecutado | Power BI Desktop (candidato; licencia ND) | ADR-05 [P] |
| Revisión de Costos | Validación y decisión humana | No automatizar decisiones económicas | Principio |

![Figura 4. Vista TO-BE: capas, flujo por lotes y destino analítico separado. Elaboración propia con IA, v0.1, 13/11/2026.](../../arquitectura/semana-07/figura-04-arquitectura-to-be.png)

**Restricciones explícitas.** No escribir resultados de costo en el ERP. No duplicar
venta, facturación ni planilla. No exponer MySQL a Internet. No enviar datos personales
a servicios SaaS sin autorización. La primera PoC usa archivos sintéticos locales y
ejecución manual reproducible.

<!-- pagebreak -->

## 09 / Vista de datos TO-BE: modelo analítico

### Hechos, dimensiones y contrato de datos

El destino analítico propone un modelo dimensional acotado (esquema estrella) para
comparar previsto y ejecutado por obra/partida/tiempo.

| Tabla | Tipo | Grano | Atributos técnicos propuestos |
|---|---|---|---|
| `hecho_ejecucion` | Hecho | obra · partida · periodo | metrado_ejecutado, hh, costo_ejecutado (medidas aditivas) |
| `hecho_presupuesto` | Hecho | obra · partida · periodo | cantidad_presupuestada, costo_previsto |
| `dim_obra` | Dimensión | obra | obra_id (clave), contexto, estado |
| `dim_partida` | Dimensión | partida | obra_id+partida_id (clave compuesta), unidad, categoría |
| `dim_tiempo` | Dimensión | periodo | fecha/periodo, año, mes, trimestre |

**Contrato de datos (E-2).** Antes de extraer se acuerdan identificadores, unidades,
granularidad y permisos. Un **custodio de datos** (rol propuesto para Costos) aprueba
unidades y granularidad. Sin este contrato, la carga no avanza (condición E-2 → E-3).

![Figura 5. Vista de datos TO-BE: esquema estrella y contrato de datos. Elaboración propia con IA, v0.1, 13/11/2026.](../../arquitectura/semana-07/figura-05-modelo-analitico.png)

**Lectura correcta.** El modelo es **propuesto** y acotado; su tamaño y fórmulas deben
ser revisados por Costos antes de implementarse (ADR-04). No se proyecta un data lake
ni un lakehouse en el primer TO-BE.

<!-- pagebreak -->

## 10 / Vista de integración TO-BE: extracción por lotes y contratos

| Mecanismo | Diseño propuesto | Condición / riesgo | Fuente |
|---|---|---|---|
| Extracción por lotes | Lotes acotados, ventana y límite de duración; destino separado | Medir ventana y permisos antes de escalar | ADR-02 |
| Cuenta de solo lectura | Vistas aprobadas; sin escritura al ERP | Inventario de accesos pendiente | DT-05/DT-09 |
| API-first | Contratos de datos cuando exista consumidor (P-03) | No fuerza API en el piloto CSV | D-09 |
| Gateway (futuro) | Conexión saliente para fuentes privadas si se usa Power BI Service | Requiere licencia, identidades y roles | Microsoft (2026a) |
| No exposición | MySQL no se expone a Internet | Regla dura de seguridad | Principio |

<!-- pagebreak -->

## 11 / Vista de despliegue y operación

### Base mínima y herramientas condicionadas

La operación parte de una base mínima y solo incorpora herramientas cuando la
evidencia de fricción o escala lo justifica (proporcionalidad).

| Elemento | Criterio de incorporación | Estado |
|---|---|---|
| Script/programador aprobado, SQL/Python, Git, pruebas, logs | Base mínima desde el piloto | [P]; ADR-03/ADR-06 |
| Réplica de datos | Solo si no hay ventana segura de extracción | Condicionada |
| Airflow | Solo si hay dependencias/reintentos ingobernables | Condicionada |
| dbt | Solo si hay muchos modelos y soporte compatible | Condicionada |
| Prometheus/Grafana | Solo si hay servicios/alertas sostenidos | Condicionada |
| CI | Solo si hay repo/runner/secretos autorizados | Condicionada |

**Observabilidad (T10).** Empezar con tres señales: estado, duración y frescura de la
carga (E-7). **Logs, alertas y recuperación:** el fallo debe ser visible y la repetición
ensayada. RAG, agentes, eventos y lakehouse quedan **fuera** del primer TO-BE.

<!-- pagebreak -->

## 12 / Seguridad y gobierno

| Control | Mecanismo | Base |
|---|---|---|
| Ciclo de desarrollo seguro | Pruebas, revisión, versionado, secretos fuera del repositorio | SSDF 1.1 final (Souppaya et al., 2022) |
| Permisos económicos | Matriz de permisos por rol (responde a DT-09) | ADR-05 |
| Acceso a BI compartido | Row-Level Security limita al rol Viewer (no Admin/Member/Contributor) | Microsoft (2026b) |
| Fuentes privadas | Gateway con conexión saliente; no exponer la BD | Microsoft (2026a) |
| Datos personales | No enviar a SaaS sin autorización; anonimizar en analítica | Principio |
| Revisión humana | Toda decisión económica conserva supervisión | Principio TO-BE |

<!-- pagebreak -->

## 13 / Atributos de calidad y requisitos no funcionales

| Atributo | Expectativa arquitectónica | Medida / estado |
|---|---|---|
| Comparabilidad | Unidades y granularidad comunes (DT-01/DT-02) | Reglas definidas; medición ND |
| Reproducibilidad | Extracción y transformación idempotente y versionada | Diseño ADR-03; prueba pendiente |
| Trazabilidad | Problema→decisión→componente y linaje de datos | Registrado en ADR/DT |
| Confidencialidad | Permisos, RLS y anonimización | Matriz pendiente (DT-09) |
| Proporcionalidad | Componentes ajustados a volumen/capacidad, no a moda | Principio; sizing ND |
| Disponibilidad / rendimiento | No comprometidos sin medición | ND; no se prometen SLA |
| Observabilidad | Estado, duración, frescura | Propuesta (E-7) |

<!-- pagebreak -->

## 14 / Decisiones arquitectónicas (ADR-01–ADR-06)

| ID | Decisión | Alternativas descartadas | Trade-off | Fundamento | Riesgo / condición |
|---|---|---|---|---|---|
| **ADR-01** | Conservar ERP CodeIgniter/MySQL | Reemplazar, reescribir, complementar | Dependencia del código existente vs. migración injustificada | D-02 + aclaración; CodeIgniter Foundation (2022) no identifica versión instalada | Inventariar antes de intervenir |
| **ADR-02** | Lotes acotados y destino separado | BI directo, copia total, replicación | Frescura diferida + carga residual vs. aislamiento de consultas | DT-05 + principio de mínima carga | Medir ventana y permisos |
| **ADR-03** | SQL/Python versionados y ejecución simple | Airflow/dbt, ETL manual | Disciplina manual vs. infraestructura adicional | DT-03/DT-06; SSDF (Souppaya et al., 2022) | Probar idempotencia y recuperación |
| **ADR-04** | Modelo obra/partida/tiempo y contrato | Planillas separadas, esquema genérico | Homologación exigida vs. indicadores comparables | P-01; Thoughtworks (2025); H1-v1.2 pendiente | Costos aprueba unidades/granularidad |
| **ADR-05** | BI local; compartir condicionado | Dashboard del ERP, self-hosted, Service | Menos operación de presentación vs. costo/flujo externo | H3 pendiente; Microsoft (2026a, 2026b) | Licencias, permisos, piloto, revisión |
| **ADR-06** | Logs, pruebas y revisión desde el piloto | Informalidad, stack completo | Menos automatización inicial vs. mantenibilidad | DT-07/DT-08; SSDF 1.1 | Designar responsable operativo |

**Trazabilidad.** Cada deuda P1/P2/P3 del §07 remite a un ADR, y cada ADR a un
componente de respuesta del §08/§09. Esta cadena es la exigida por la guía del hito
(problema → decisión → componente).

<!-- pagebreak -->

## 15 / Mapa de dependencias y condiciones de avance

Los habilitadores son **prerrequisitos**, no una ruta crítica con duraciones
calculadas. No se estiman tiempos.

| ID | Habilitador | Depende de | Criterio de avance | Responsable propuesto |
|---|---|---|---|---|
| **F-01** | Alcance y datos | — | Validación humana y política | Equipo / Gerencia |
| **E-1** | Formación mínima | F-01 | Evaluación de skills y guía | TI / Costos |
| **E-2** | Contrato de datos | F-01 | IDs, unidades, granularidad, permisos | Costos / datos |
| **E-3** | Extracto aislado | E-2 | Manifiesto y separación de objetivos | TI |
| **E-4** | Validación y carga | E-3 | Pruebas, conciliación y repetición | TI |
| **E-5** | Modelo separado | E-4 | Hechos y fórmulas revisados | TI / Costos |
| **E-6** | BI y permisos | E-5, E-1 | Casos de uso/acceso revisados | Costos / TI |
| **E-7** | Logs / recuperación | E-4 | Fallo visible y repetición ensayada | TI |
| **E-8** | Pruebas / revisión | E-2 | Versionado y pruebas (no depende de Airflow) | TI / revisor |
| **E-9** | Evaluación del piloto | E-6, E-7, E-8 | Medir H1-v1.2/H2/H3 antes de escalar | Costos / equipo |
| **E-10** | Revisar Radar/arquitectura | E-9 | Continuar/modificar/detener documentado | Equipo |

![Figura 6. Mapa de dependencias de habilitadores del TO-BE. Elaboración propia con IA, v0.1, 13/11/2026.](../../arquitectura/semana-07/figura-06-mapa-de-dependencias.png)

<!-- pagebreak -->

## 16 / Roadmap tecnológico 2026–2029

| Horizonte | Propósito | Iniciativas | Condición de avance |
|---|---|---|---|
| **2026 · Validar y medir** | Entender el estado actual | AS-IS, inventario de datos, línea base, reglas de calidad, métricas de rendimiento | Datos y brecha validados |
| **2027 · Integrar y visualizar** | Capacidades base | APIs, gobierno de datos, modelo analítico proporcional, BI, observabilidad | Indicadores confiables y uso probado |
| **2028 · Experimentar** | Evaluar lo de mayor incertidumbre | PoC de arquitectura analítica, IA generativa supervisada, posible RAG | Resultados medibles, riesgos controlados, costo aceptable |
| **2029 · Consolidar y escalar** | Operar solo lo de valor demostrado | Automatización controlada, optimización, FinOps, actualización arquitectónica | Beneficio sostenido y capacidad operativa |

**Cadena de dependencia.** AS-IS validado → línea base y calidad de datos → integración
y gobierno → BI y comparación previsto–real → PoC de arquitectura e IA → evaluación
económica, seguridad y escalamiento. No se adelantan: agentes que modifiquen
presupuestos, Platform Engineering sin evidencia de escala, arquitectura por eventos sin
necesidad de baja latencia verificada, FinOps avanzado sin consumo material, ni IA
generativa sobre información no validada.

<!-- pagebreak -->

## 17 / Riesgos, deuda y validez

### Amenazas a la validez

| Tipo | Amenaza | Mitigación documental |
|---|---|---|
| **Interna** | Supuestos tomados por observación | Etiquetar [S]/[K]/[P]/ND; no presentar nodos lógicos como inventario |
| **De constructo** | "Arquitectura" leída como implementación | Declarar estado propuesto; separar diseño de ejecución |
| **Externa** | Generalización a otras empresas | Caso ficticio; no auditar ni trasladar resultados |
| **Reproducibilidad** | Sin ejecución ni mediciones | Conservar figuras editables y trazabilidad; ND donde falta instrumento |

### Deuda y riesgos asociados

La deuda DT-01–DT-11 (§07) permanece priorizada cualitativamente y pendiente de
validación con responsables. Riesgos: calidad/comparabilidad de históricos (P-01),
carga sobre el ERP no medida (DT-05), confidencialidad y expectativas (P-02),
capacidad y dependencia de terceros (P-03), y adopción sin línea base (DT-11).

<!-- pagebreak -->

## 18 / Evolución, conclusiones y decisión

### Conclusiones basadas en evidencia

1. **La arquitectura AS-IS es coherente y trazable**, pero sigue siendo una fotografía
   conceptual supuesta, no un inventario físico observado.
2. **La separación operación/explotación analítica es el eje del TO-BE**: extracción por
   lotes a destino separado protege al ERP y habilita comparabilidad (ADR-02/ADR-04).
3. **La proporcionalidad gobierna la selección tecnológica**: herramientas como Airflow,
   dbt, réplica o CI se incorporan solo ante fricción o escala demostradas.
4. **La seguridad y la revisión humana son transversales** (SSDF, permisos, RLS) y no se
   posponen al final del ciclo.
5. **Quedan sin resolver** la validación humana, la línea base, las mediciones de carga,
   el costo y el ahorro: todos ND, no imputados.

### Antes de presentar

- [ ] Que el equipo revise las vistas, figuras y tablas contra el Hito I v1.2.
- [ ] Validar supuestos de topología y contrato de datos con responsables.
- [ ] Verificar fuentes y nivel de cada una (§19).
- [ ] Registrar contribuciones y aportes auténticos.
- [ ] Emitir una decisión académica explícita (aceptar/rechazar/condicionar).

> Estado final académico: BORRADOR — PENDIENTE DE VALIDACIÓN HUMANA. La coherencia
> interna y la generación editorial no constituyen aprobación académica.

<!-- pagebreak -->

## 19 / Referencias y trazabilidad

### Referencias APA 7

- CodeIgniter Foundation. (2022). *Database reference*. https://codeigniter.com/user_guide/database/
- International Organization for Standardization. (2011). *ISO/IEC/IEEE 42010:2011 — Systems and software engineering — Architecture description*. ISO. https://www.iso.org/standard/46333.html
- Kruchten, P. (1995). Architectural blueprints — The "4+1" view model of software architecture. *IEEE Software, 12*(6), 42–50. https://doi.org/10.1109/52.469759
- Microsoft. (2026a). *On-premises data gateways in Power BI*. Microsoft Learn. https://learn.microsoft.com/power-bi/connect-data/service-gateway-onprem
- Microsoft. (2026b). *Row-level security (RLS) with Power BI*. Microsoft Learn. https://learn.microsoft.com/power-bi/enterprise/service-admin-rls
- Souppaya, M., Scarfone, K., & Dodson, D. (2022). *Secure Software Development Framework (SSDF) Version 1.1: Recommendations for mitigating the risk of software vulnerabilities* (NIST SP 800-218). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-218
- Thoughtworks. (2025). *Technology Radar* (Vol. 32). Thoughtworks. https://www.thoughtworks.com/radar

### Nota de límites de las fuentes

NIST SP 800-218 es una recomendación normativa de nivel alto. ISO/IEC/IEEE 42010 y
Kruchten (1995) son referencias de modelado arquitectónico (estándar y artículo de
IEEE Software). Las páginas de Microsoft (2026a, 2026b) y CodeIgniter Foundation (2022)
son **documentación de proveedor**, no literatura arbitrada: se usan como referencia
técnica de producto, no como evidencia de beneficios. Thoughtworks (2025) es una
publicación industrial de tendencias. **La IA no se usa como fuente bibliográfica.**
No se afirman beneficios tecnológicos sin contexto, evidencia y condiciones de validez.

### Anexos reproducibles del repositorio

| Artefacto | Ruta |
|---|---|
| Hito I v1.2 (fotografía base) | `documentos/proyecto/Semana5_Hito_I_v1.2.md` |
| AI-Native SDLC v0.2 (S6) | `documentos/proyecto/Semana6_AI_Native_SDLC_v0.2.md` |
| Figuras SVG/PDF/PNG de S7 | `arquitectura/semana-07/` |
| Diagramas AS-IS/TO-BE del Hito I | `arquitectura/revision-v1.2/` |
| Decisiones y registros | `gestion/registros/` |
| Deuda técnica y ADR | Hito I v1.2, §§7–8 |
| Verificación de fuentes S7 | `fuentes/semana-07/VERIFICACION_FUENTES.md` |
| Auditoría y revisión | `evidencias/semana-07/` |
