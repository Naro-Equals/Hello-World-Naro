# Mundo Neralu — Hola-Mundo-Naro

La ruta mas rapida desde la solicitud hasta la produccion con **Mundo Neralu**.

## Acerca del proyecto
**Hola-Mundo-Naro** es el repositorio base del ecosistema **Mundo Neralu**.

1. Entorno practico para ramas, *commits*, *pull requests* y control de versiones.
2. Scripts base, documentacion y pruebas automatizadas con `pytest`.

## Estructura
```text
Hello-World-Naro/
├── src/
├── pruebas/
├── pytest.ini
└── README.md'@ | Set-Content -Path "README.md" -Encoding UTF8

@'
from datetime import datetime, timezone
import json

def saludar(
proyecto: str = "Mundo Neralu",
motor: str = "Neralu Engine",
) -> dict:
return {
"repo": "Hola-Mundo-Naro",
"proyecto": proyecto,
"motor": motor,
"estado": "listo",
"timestamp_utc": datetime.now(timezone.utc).isoformat(),
}

if name == "main":
payload = saludar()
print(f"Hola Mundo desde {payload['proyecto']} ({payload['motor']})")
print(json.dumps(payload, ensure_ascii=False))
