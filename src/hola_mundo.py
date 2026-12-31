from datetime import datetime, timezone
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

if name == "main":
payload = saludar()
print(f"Hola Mundo desde {payload['proyecto']} ({payload['motor']})")
print(json.dumps(payload, ensure_ascii=False))
