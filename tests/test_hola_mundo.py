from datetime import datetime
import json

from src.hola_mundo import construir_parser, formatear_saludo, main, saludar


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


def test_formatear_saludo_texto_y_json():
    payload = {"proyecto": "Demo", "motor": "Engine"}
    assert formatear_saludo(payload, como_json=False) == "Hola Mundo desde Demo (Engine)"
    parsed = json.loads(formatear_saludo(payload, como_json=True))
    assert parsed["proyecto"] == "Demo"


def test_main_con_argumentos(capsys):
    code = main(["--proyecto", "Neralu", "--motor", "CLI"])
    captured = capsys.readouterr()
    assert code == 0
    assert "Hola Mundo desde Neralu (CLI)" in captured.out


def test_parser_defaults():
    args = construir_parser().parse_args([])
    assert args.proyecto == "Grupo Tonalix"
    assert args.motor == "Tonalix Gemini Engine"
    assert args.json is False
