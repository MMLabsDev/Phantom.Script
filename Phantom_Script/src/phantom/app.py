from phantom.ui.screens import menu, table, ayuda
from phantom.ui.handlers import opcion_b64_a_imagen, opcion_imagen_a_b64, limpiar_pantalla

def main():
    menu()
    while True:
        table()
        try:
            user = int(input("Select Function > "))
        except ValueError:
            print("Please enter a number between 1 and 5.")
            continue

        if user == 1:
            opcion_imagen_a_b64()
        elif user == 2:
            opcion_b64_a_imagen()
        elif user == 3:
            ayuda()
        elif user == 4:
            limpiar_pantalla()
            menu()
        elif user == 5:
            print("Bye!")
            break
        else:
            print("Invalid option. Choose between 1 and 5.")