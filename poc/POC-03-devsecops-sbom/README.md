# Semana 9 · Demostración de SBOM CycloneDX

El [manifiesto](composer.json) y el [lock](composer.lock) simulan la estructura mínima de un proyecto Composer y se prepararon manualmente. Los paquetes `demostracion/*` son ficticios y no se ofrecen para instalación. El conversor procesa este caso cerrado; para un proyecto real se debe usar un generador soportado que cubra dependencias resueltas, variantes y artefactos efectivamente empaquetados.

Desde la raíz del repositorio, generar en una ruta nueva:

```powershell
$base = 'poc/POC-03-devsecops-sbom'
$salida = Join-Path $env:TEMP ("s09-" + [guid]::NewGuid() + ".cdx.json")
python -X utf8 -B "$base/generar_sbom.py" $salida
Get-FileHash "$base/sbom-demo.cdx.json", $salida
```

**Evidencia del 11/12/2026:** [SBOM generado](sbom-demo.cdx.json), validado con `jsonschema` contra el [esquema oficial CycloneDX 1.7](https://github.com/CycloneDX/specification/blob/1.7/schema/bom-1.7.schema.json). El grafo resultante contiene una aplicación, dos bibliotecas y dos relaciones: aplicación → validador directo → catálogo transitivo. El hash compara el JSON generado; no es el de un artefacto desplegado.

SHA-256: `bb246d0d1fb9199bda23cc0a474b384a04afe42386795f111b8abc2bf4b23cda`.

La ejecución no necesita PHP, Composer ni red. El esquema se consultó aparte para validar la salida. No se construyó un artefacto PHP, no se ejecutó SCA y no se midió cobertura del ERP.
