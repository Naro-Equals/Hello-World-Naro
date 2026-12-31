from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json


def saludar(
    proyecto: str = "Grupo Tonalix",
    motor: str = "Tonalix Gemini Engine",
) -> dict[str, str]:
    return {
        "repo": "Hola-Mundo-Naro",
        "proyecto": proyecto,
        "motor": motor,
        "estado": "listo",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }


def formatear_saludo(payload: dict[str, str], como_json: bool = False) -> str:
    if como_json:
        return json.dumps(payload, ensure_ascii=False, indent=2)
    return f"Hola Mundo desde {payload['proyecto']} ({payload['motor']})"


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLI de ejemplo para Hola-Mundo-Naro")
    parser.add_argument("--proyecto", default="Grupo Tonalix", help="Nombre del proyecto")
    parser.add_argument("--motor", default="Tonalix Gemini Engine", help="Motor o entorno")
    parser.add_argument("--json", action="store_true", help="Imprimir salida en JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = construir_parser().parse_args(argv)
    payload = saludar(proyecto=args.proyecto, motor=args.motor)
    print(formatear_saludo(payload, como_json=args.json))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
