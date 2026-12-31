from datetime import datetime
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.hola_mundo import saludar


def test_saludar_valores_por_defecto():
    resultado = saludar()
    assert resultado["repo"] == "Hola-Mundo-Naro"
    assert resultado["proyecto"] == "Grupo Tonalix"
    assert resultado["motor"] == "Tonalix Gemini Engine"
    assert resultado["estado"] == "listo"
    datetime.fromisoformat(resultado["timestamp_utc"])


def test_saludar_valores_personalizados():
    resultado = saludar(proyecto="Mundo Neralu", motor="Custom Engine")
    assert resultado["proyecto"] == "Mundo Neralu"
    assert resultado["motor"] == "Custom Engine"
    assert resultado["estado"] == "listo"
