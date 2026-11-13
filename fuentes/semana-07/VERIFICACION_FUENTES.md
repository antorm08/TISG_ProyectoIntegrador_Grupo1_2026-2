# Verificación de fuentes — Semana 7 · Arquitectura técnica v0.1

**BORRADOR · pendiente de revisión del equipo.** La IA no se usa como fuente
bibliográfica. Cada referencia se usa dentro de su alcance y con sus límites declarados.
No se afirman beneficios tecnológicos sin contexto, evidencia y condiciones de validez.

| ID | Fuente | Nivel | Afirmaciones que sostiene en S7 | Límites |
|---|---|---|---|---|
| FV-01 | ISO/IEC/IEEE 42010:2011 | 1 (estándar) | Marco de descripción arquitectónica por puntos de vista (§02) | Marco general; no prescribe el caso |
| FV-02 | Kruchten (1995), IEEE Software | 2 (artículo) | Modelo de vistas 4+1 como referencia de modelaje (§02) | Artículo de 1995; no norma obligatoria |
| FV-03 | Souppaya, Scarfone & Dodson (2022), NIST SP 800-218 | 1 (recomendación) | Prácticas SSDF: pruebas, revisión, versionado, secretos (§12, ADR-03/ADR-06) | Recomendación, no certificación |
| FV-04 | Microsoft (2026a), gateways Power BI | 4 (doc. proveedor) | Gateway de conexión saliente para fuentes privadas (§10, §12) | Documentación de producto; licencia ND |
| FV-05 | Microsoft (2026b), RLS Power BI | 4 (doc. proveedor) | RLS limita al rol Viewer (§12, ADR-05) | Documentación de producto; no prueba de implementación |
| FV-06 | CodeIgniter Foundation (2022), DB reference | 4 (doc. proveedor) | Referencia del stack aclarado; no identifica versión instalada (ADR-01) | No confirma versión ni configuración real |
| FV-07 | Thoughtworks (2025), Technology Radar | 3 (publicación industrial) | Pensamiento de producto de datos / proporcionalidad (ADR-04) | Tendencias; no benchmark ni evidencia del caso |

## Nota de nivel y pertinencia

Se usan ≥3 fuentes relevantes con al menos una de nivel 1/2 (ISO 42010, Kruchten,
NIST SP 800-218). Las páginas de Microsoft y CodeIgniter son **documentación de
proveedor** (nivel 4): referencia técnica de producto, no literatura arbitrada ni
evidencia de beneficios. Thoughtworks es publicación industrial (nivel 3).

## Revisión humana pendiente

Ninguna afirmación de este documento se da por validada. La verificación de que las
fuentes respaldan lo que se les atribuye corresponde al equipo antes de presentar.
