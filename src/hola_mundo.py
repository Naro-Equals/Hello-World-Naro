from datetime import datetime, timezone
import argparse
import json


def saludar(
    proyecto: str = "Mundo Neralu",
    motor: str = "Neralu Engine",
) -> dict:
    return {
        "repo": "Hello-World-Naro",
        "proyecto": proyecto,
        "motor": motor,
        "estado": "listo",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Saludo base de Mundo Neralu")
    parser.add_argument("--json", action="store_true", help="Imprime solo JSON")
    parser.add_argument("--proyecto", default="Mundo Neralu")
    parser.add_argument("--motor", default="Neralu Engine")
    args = parser.parse_args()

    payload = saludar(proyecto=args.proyecto, motor=args.motor)
    if args.json:
        print(json.dumps(payload, ensure_ascii=False))
    else:
        print(f"Hola Mundo desde {payload['proyecto']} ({payload['motor']})")


if __name__ == "__main__":
    main()
