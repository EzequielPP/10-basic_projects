from calculadora import Calculadora
from menu import Menu

menu = Menu()
calculadora = Calculadora()

using = True
while using:
    menu.print_menu()
    try:
        user_input = int(input("Elige una opcion del menu: "))
    except ValueError:
        print("Porfavor introduzca el numero correcto!")
        user_input = 0

    match user_input:
        case 1:
            calculadora.interes_simple()
        case 2:
            calculadora.interes_compuesto()
        case 3:
            calculadora.ahorro_mensual()
        case 4:
            calculadora.prestamo()
        case 5:
            break
        case _:
            print("Introduzca un numero valido del menu")
