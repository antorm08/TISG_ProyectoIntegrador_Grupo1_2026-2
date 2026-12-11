# Semana 11 · Insumos para diapositivas

Grupo 1 · Tendencias en Ingeniería de Software y Gestión · v0.1 · 11/12/2026. Guion de 7 diapositivas; los textos en «decir» son notas para exponer.

| # | Título y texto para colocar | Recurso visual | Decir |
|---|---|---|---|
| 1 | **¿Qué datos necesita el caso?** 14 fuentes lógicas: 7 del ERP (obras, partidas, actividades, tareo, metrados, compras, presupuesto), referencia (catálogo de unidades), documentos y telemetría. | Tabla resumida del §2 con iconos por grupo. | «No inventamos tablas: son conjuntos lógicos. El esquema real del ERP todavía hay que levantarlo con TI». |
| 2 | **Clasificar antes de mover.** Sensibilidad: Interna / Confidencial / Restringida. Criticidad: Alta / Media / Baja. Tareo = datos personales (Ley 29733). | Matriz 3×3 con DS-04, DS-06 y DS-07 resaltados. | «El tareo es el dato más delicado: al almacén solo llegan horas agregadas, nunca la identidad del trabajador». |
| 3 | **Arquitectura proporcional.** Data mart dimensional separado del ERP, con zonas de aterrizaje, cuarentena y staging. Sin lakehouse, streaming ni índice vectorial al inicio. | [Figura 1](../../arquitectura/semana-11/figura-01-arquitectura-de-datos.png). | «Una sola fuente relacional y preguntas conocidas: un esquema estrella las responde. Lo demás queda condicionado a una necesidad medida». |
| 4 | **Del ERP al tablero, paso a paso.** Solicitar → extraer → validar → transformar → publicar → consumir. Si falla una regla, el lote queda retenido. | [Figura 3](../../arquitectura/semana-11/figura-03-flujo-y-linaje.png). | «Cada paso deja un identificador. Con eso respondemos de dónde salió cualquier cifra del tablero». |
| 5 | **Matriz fuente → transformación → destino → consumidor → control.** Ejemplo: tareo → agregar HH sin identidad → hecho_ejecucion.hh → Costos → DQ-09. | Tres filas de la matriz del §6. | «La matriz es el linaje por columna: dice qué dato alimenta cada medida y qué control lo protege». |
| 6 | **Calidad y gobierno mínimos.** 11 reglas DQ (5 ya probadas en la POC-02), ficha de catálogo obligatoria, retención por zona, acceso por rol. | Lista DQ con bloqueante/advertencia; tabla de acceso por rol. | «Ninguna regla corrige datos sola. Retiene el lote y avisa a Costos, que corrige en la fuente». |
| 7 | **Centralizar la plataforma, distribuir la responsabilidad.** Almacén y pipeline centrales; cada conjunto con dueño de negocio y contrato. Asistente RAG solo con documentos aprobados. | Dos columnas: central / por dominio. | «Data Mesh supone muchos dominios con equipos propios; aquí no los hay. Tomamos el dueño por dato y el contrato, no la malla». |

**Fuentes breves para los pies:** ISO/IEC 25012:2008, NIST FIPS 199, Ley N.° 29733 y D. S. 016-2024-JUS, DAMA-DMBOK (2017), Kimball y Ross (2013), Dehghani (2019), Armbrust et al. (2021). [Referencias completas](../../documentos/proyecto/Semana11_Arquitectura_Datos_v0.1.md#14-referencias).

## Preguntas para la defensa

- **¿Por qué no un lakehouse?** La fuente es relacional y el volumen es ND. Un lakehouse sirve para datos variados o a gran escala junto con ML; aquí añadiría operación sin resolver un problema actual. Se revisa si el volumen o la variedad lo exigen.
- **¿Por qué no un vector store si hay RAG?** El corpus inicial es pequeño. S7 ya dejó el índice vectorial como opcional: se incorpora solo si la búsqueda textual o híbrida falla en la evaluación de recuperación.
- **¿Qué pasa si un lote trae una unidad que no está en el catálogo?** DQ-06 lo retiene en cuarentena con su diagnóstico. Costos corrige en la fuente y se reintenta con el mismo lote_id; lo ya publicado no cambia.
- **¿Cómo protegen los datos personales?** El tareo se agrega en staging y el detalle se borra; DQ-09 bloquea cualquier lote con identificadores personales en la zona analítica. El asistente no accede al almacén.
- **¿Qué está probado y qué no?** Probado con datos sintéticos: las reglas equivalentes a DQ-01–DQ-05 (POC-02). Todo lo demás es diseño.
