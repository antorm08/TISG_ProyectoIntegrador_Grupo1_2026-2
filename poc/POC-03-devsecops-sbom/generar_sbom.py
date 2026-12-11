"""Convierte exclusivamente el fixture sintético S9 a CycloneDX 1.7."""

import argparse
import json
from pathlib import Path


DIRECTORIO = Path(__file__).resolve().parent
ESQUEMA = "https://cyclonedx.org/schema/bom-1.7.schema.json"


def generar_sbom():
    manifiesto = json.loads((DIRECTORIO / "composer.json").read_text(encoding="utf-8"))
    lock = json.loads((DIRECTORIO / "composer.lock").read_text(encoding="utf-8"))
    paquetes = {paquete["name"]: paquete for paquete in lock["packages"]}
    referencias = {
        nombre: f"pkg:composer/{nombre}@{paquete['version']}"
        for nombre, paquete in paquetes.items()
    }
    raiz = f"pkg:composer/{manifiesto['name']}@{manifiesto['version']}"
    componentes = []
    dependencias = [
        {"ref": raiz, "dependsOn": sorted(referencias[nombre] for nombre in manifiesto["require"])}
    ]
    for nombre, paquete in sorted(paquetes.items()):
        referencia = referencias[nombre]
        componentes.append(
            {
                "type": "library",
                "bom-ref": referencia,
                "name": nombre,
                "version": paquete["version"],
                "purl": referencia,
            }
        )
        dependencias.append(
            {
                "ref": referencia,
                "dependsOn": sorted(referencias[requisito] for requisito in paquete.get("require", {})),
            }
        )
    return {
        "$schema": ESQUEMA,
        "bomFormat": "CycloneDX",
        "specVersion": "1.7",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "bom-ref": raiz,
                "name": manifiesto["name"],
                "version": manifiesto["version"],
                "purl": raiz,
                "description": "Ejemplo académico sintético; no inventario del ERP.",
            },
            "tools": {
                "components": [{"type": "application", "name": "generar_sbom.py", "version": "0.1.0"}]
            },
        },
        "components": componentes,
        "dependencies": dependencias,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("salida", type=Path, help="Ruta nueva para el SBOM")
    args = parser.parse_args()
    contenido = json.dumps(generar_sbom(), ensure_ascii=False, indent=2)
    with args.salida.open("x", encoding="utf-8", newline="\n") as archivo:
        archivo.write(contenido + "\n")
