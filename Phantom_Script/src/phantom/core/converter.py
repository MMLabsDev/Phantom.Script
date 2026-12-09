import base64

def imagen_a_base64(ruta_imagen, ruta_salida_txt=None):
    """Convierte una imagen a Base64. Si se da ruta_salida_txt, guarda el texto ahí"""
    with open(ruta_imagen, "rb") as f:
        datos_binarios = f.read()
    texto_base64 = base64.b64encode(datos_binarios).decode("utf-8")
    if ruta_salida_txt:
        with open(ruta_salida_txt, "w", encoding="utf-8") as f:
            f.write(texto_base64)
    return texto_base64


def base64_a_imagen(texto_base64, ruta_salida_imagen):
    """Reconstruye una imagen a partir de texto Base64."""
    datos_binarios = base64.b64decode(texto_base64)
    with open(ruta_salida_imagen, "wb") as f:
        f.write(datos_binarios)