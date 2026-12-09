from phantom.ui.colors import PURPLE, VIOLET, LAVENDER, RESET

def menu():
    print(
        PURPLE + r"""
    ██████╗ ██╗  ██╗ █████╗ ███╗   ██╗████████╗ ██████╗ ███╗   ███╗     ████████
    ██╔══██╗██║  ██║██╔══██╗████╗  ██║╚══██╔══╝██╔═══██╗████╗ ████║   ████████████
    ██████╔╝███████║███████║██╔██╗ ██║   ██║   ██║   ██║██╔████╔██║  ███  ███  ████
    ██╔═══╝ ██╔══██║██╔══██║██║╚██╗██║   ██║   ██║   ██║██║╚██╔╝██║   ████████████
    ██║     ██║  ██║██║  ██║██║ ╚████║   ██║   ╚██████╔╝██║ ╚═╝ ██║   ██ ██ ██ ██
    ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝   ╚═╝    ╚═════╝ ╚═╝     ╚═╝    ██ ██ ██ ██
    """ + RESET
        + VIOLET + r"""
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """ + LAVENDER + r"""
                    PHANTOM.SCRIPT • V1.0
                        by M.MLabs.Dev
    """ + VIOLET + r"""
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """ + RESET
    )

def table():
    print(PURPLE + r"""
  ┌─[ MAIN MENU ]
  │
  ├── ∎ [01] Image -> B64
  ├── ∎ [02] B64 -> Image
  ├── ∎ [03] How use it?
  ├── ∎ [04] Reset
  ├── ∎ [05] Exit
  │
  └──[root@HAcker]─> _

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
       SYSTEM STATUS: READY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """ + RESET)

def ayuda():
    print("Select Language [ES - EN]")
    idioma = input("> ").strip().lower()
    match idioma:
        case "es":
            print("""
    ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
    -                      Phantom.Script                           -
    ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
        Para usar Phantom, necesitas dos cosas; primero, la ruta de
        tu imagen .png (la puedes conseguir arrastrando y soltando
        la imagen aquí), y segundo, el nombre con el que desees que
        se guarde tu archivo .txt (aunque no es necesario, te lo
        recomiendo para evitar nombres repetidos).

        ‣ Para convertir imágenes a base64:
        Selecciona la opción 1, sube la ubicación de tu foto
        (recuerda que debe ser .png o .jpg), selecciona un nombre
        para tu archivo .txt (opcional) y haz enter.
        Encontrarás el .txt en la misma carpeta en la que tengas
        Phantom (por lo que te recomiendo tener una carpeta especial).

        ‣ Para convertir un base64 a imagen:
        Selecciona el archivo .txt del código base64 y sube su
        ubicación a Phantom. Selecciona un nombre para tu imagen
        reconstruida y encuéntrala en la misma carpeta
        en la que se encuentra Phantom.

        • ¡Suerte en tu misión!
        """)
        case "en":
            print("""
    ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
    -                      Phantom.Script                           -
    ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
        To use Phantom, you need two things; first, the path to your .png
        image (you can get it by dragging and dropping the image here),
        and second, the name you want your .txt file to be saved as
        (although not necessary, I recommend it to avoid duplicate names).

        ‣ To convert images to base64:
        Select option 1, upload the location of your photo (remember it
        must be .png or .jpg), choose a name for your .txt file
        (optional), and press enter. You will find the .txt in the
        same folder where you have Phantom (so I recommend having a special
        folder).

        ‣ To convert a base64 to an image:
        Select the .txt file with the base64 code and upload its location
        to Phantom. Choose a name for your reconstructed image
        and you will find it in the same folder where Phantom is located.

        • Good luck on your mission!
        """)
        case _:
            print("Invalid language. Use ES or EN.")
