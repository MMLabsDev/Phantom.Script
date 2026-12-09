import binascii
import os
from phantom.core.converter import imagen_a_base64, base64_a_imagen

def opcion_imagen_a_b64():
    ruta_imagen = input("Image route > ").strip().strip('"')
    print("Do you wish a name for your .txt? [YES] / [NO]")
    resp = input("> ").strip().lower()

    if resp in ("yes", "y"):
        name = input("Choose a name for your .txt > ").strip() or "foto"
    else:
        name = "foto"
    if not name.lower().endswith(".txt"):
        name += ".txt"

    try:
        b64 = imagen_a_base64(ruta_imagen, name)
        print(f"Image encoded -> {name}\n{b64[:50]} ...")
    except FileNotFoundError:
        print("File not found. Check the route.")
    except OSError as e:
        print(f"Could not read/write the file: {e}")


def opcion_b64_a_imagen():
    ruta_txt = input("Base64 file route > ").strip().strip('"')
    try:
        with open(ruta_txt, "r", encoding="utf-8") as f:
            texto_leido = f.read().strip()
    except FileNotFoundError:
        print("File not found. Check the route.")
        return
    except OSError as e:
        print(f"Could not read the file: {e}")
        return

    ruta_salida = input("Output image route (e.g. result.png) > ").strip().strip('"')
    if not ruta_salida:
        ruta_salida = "reconstruida.png"

    try:
        base64_a_imagen(texto_leido, ruta_salida)
        print(f"Image reconstructed successfully -> {ruta_salida}")
    except (binascii.Error, ValueError):
        print("The file does not contain valid Base64.")
    except OSError as e:
        print(f"Could not write the image: {e}")

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")