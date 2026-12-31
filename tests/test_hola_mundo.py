from datetime import datetime
from src.hola_mundo import saludar


def test_saludar_valores_por_defecto():
    resultado = saludar()
    assert resultado["repo"] == "Hello-World-Naro"
    assert resultado["proyecto"] == "Grupo Tonalix"
    assert resultado["motor"] == "Tonalix Gemini Engine"
    assert resultado["estado"] == "listo"
    datetime.fromisoformat(resultado["timestamp_utc"])


def test_saludar_valores_personalizados():
    resultado = saludar(proyecto="Mundo Neralu", motor="Custom Engine")
    assert resultado["proyecto"] == "Mundo Neralu"
    assert resultado["motor"] == "Custom Engine"
    assert resultado["estado"] == "listo"
