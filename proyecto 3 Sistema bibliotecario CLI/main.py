from menu import Menu
from system import System

menu = Menu()
system = System()

using = True
while using:
    menu.print_menu()
    try:
        menu.print_line()
        user_choice = int(input("Seleccion una opcion del menu: "))
        menu.print_line()
    except ValueError:
        user_choice = 0

    match user_choice:
        case 1:
            system.view_books()
        case 2:
            system.add_books()
        case 3:
            system.look_for_book()
        case 4:
            system.borrow_book()
        case 5:
            system.return_book()
        case 6:
            system.edit_book()
        case 7:
            system.delete_book()
        case 8:
            break
        case _:
            menu.print_line()
            print("Seleccione un numero correcto!")
            menu.print_line()
