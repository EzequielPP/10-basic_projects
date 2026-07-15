from menu import Menu
from sistema import Sistema

using = True
sistema = Sistema()
menu = Menu()
while using:
    menu.print_menu()
    try:
        user_input = int(input("Seleccione una opcion: "))
    except ValueError:
        print("==================================================")
        print("Porfavor introduzca el numero correcto!")
        print("==================================================")
        continue

    match user_input:
        case 1:
            sistema.listar_tareas()
        case 2:
            sistema.añadir_tarea()
        case 3:
            sistema.marcar_completada()
        case 4:
            sistema.eliminar_tarea()
        case 5:
            sistema.buscar_tarea()
        case 6:
            break
