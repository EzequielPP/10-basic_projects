from menu import Menu
from system import System

menu = Menu()
system = System()

while True:
    menu.print_menu()
    try:
        user_input = int(input("Seleccione una opcion: "))
        match user_input:
            case 1:
                system.view_expenses()
            case 2:
                system.add_expense()
            case 3:
                system.look_for_expense()
            case 4:
                system.edit_expense()
            case 5:
                system.delete_expense()
            case 6:
                system.show_statistic()
            case 7:
                system.export_to_csv()
            case 8:
                print("Gracias por utilizar nuestros servicios!")
                break
            case _:
                print("Seleccione una opcion del menu!")
    except ValueError:
        print("Porfavor introduzca un numero valido")
