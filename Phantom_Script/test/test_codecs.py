import base64
from pathlib import Path

from phantom.core.converter import imagen_a_base64, base64_a_imagen
from phantom.ui.handlers import opcion_b64_a_imagen, opcion_imagen_a_b64, limpiar_pantalla

output_esperado = "iVBORw0KGgoAAAANSUhEUgAAAAQAAAAECAIAAAAmkwkpAAAAF0lEQVR4nGP4z8DAwPAfQiJY/6FcrDIAnqMP8WQU8dsAAAAASUVORK5CYII="

def test_imagen_a_base64():
    """Convierte una imagen a Base64. Si se da ruta_salida_txt, guarda el texto ahí"""
    with open("cubito.png", "rb") as f:
        datos_binarios = f.read()
    texto_base64 = base64.b64encode(datos_binarios).decode("utf-8")
    assert texto_base64 == output_esperado

def test_base64_a_imagen():
  """Reconstruye una imagen a partir de texto Base64 y verifica su codificación."""
  ruta_imagen = Path(__file__).parent / "prueba.png"

  datos_binarios = base64.b64decode(output_esperado)
  with open(ruta_imagen, "wb") as f:
    f.write(datos_binarios)

  assert test_imagen_a_base64(ruta_imagen) == output_esperado

# Estoy atascado aquí, pero trabajaré en ello :)
