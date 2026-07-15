import json

from tarea import Tarea


class Sistema:
    def __init__(self):
        self.tareas = []
        self.cargar_tareas()

    def guardar_tarea(self):
        with open("tareas.json", mode="w") as json_file:
            json.dump(self.tareas, json_file, indent=4)

    def cargar_tareas(self):
        try:
            with open("tareas.json", mode="r") as json_file:
                self.tareas = json.load(json_file)

            if self.tareas:
                max_id = max(tarea["id"] for tarea in self.tareas)
                Tarea._contador_ids = max_id + 1

        except (FileNotFoundError, json.JSONDecodeError):
            self.tareas = []

    def añadir_tarea(self):
        nombre_tarea_usuario = input("Introduzca el nombre de la tarea: ")

        if nombre_tarea_usuario == "":
            print("==================================================")
            print("Introduce un nombre valido")
            print("==================================================")

        else:
            tarea_a_agregar = Tarea(nombre_tarea_usuario)

            self.tareas.append(tarea_a_agregar.dict_info)
            self.guardar_tarea()
            print("==================================================")
            print("Tarea agregada correctamente!")
            print("==================================================")

    def listar_tareas(self):
        if not self.tareas:
            print("==================================================")
            print("No hay tareas registradas.")
            print("==================================================")

        else:
            print("==================================================")
            for tar in self.tareas:
                print(f"ID: {tar['id']}")
                print(tar["nombre"])
                print(tar["estado"])
                print("\n")

            print("==================================================")

    def marcar_completada(self):
        try:
            id_marcar = int(input("Introduzca el id de la tarea completada: "))
        except ValueError:
            print("==================================================")
            print("Porfavor introduzca un valor numerico!")
            id_marcar = 0000

        encontrada = False
        for dict1 in self.tareas:
            if dict1["id"] == id_marcar:
                dict1["estado"] = "Completada"
                print("==================================================")
                print("Tarea Completada")
                print("==================================================")
                encontrada = True
                self.guardar_tarea()

        if not encontrada:
            print("==================================================")
            print("No existe una tarea con ese ID.")
            print("==================================================")

    def eliminar_tarea(self):
        try:
            id_marcar = int(input("Introduzca el id de la tarea a eliminar: "))
        except ValueError:
            print("==================================================")
            print("Porfavor introduzca un valor numerico!")
            id_marcar = 0000

        encontrada = False
        for i, dic in enumerate(self.tareas):
            if dic.get("id") == id_marcar:
                del self.tareas[i]
                print("==================================================")
                print("Tarea eliminada")
                print("==================================================")

                encontrada = True
                self.guardar_tarea()
                break

        if not encontrada:
            print("==================================================")
            print("No existe una tarea con ese ID.")
            print("==================================================")

    def buscar_tarea(self):
        tarea_a_buscar = input("Ingrese el nombre de la tarea a buscar: ").lower()
        filtered_list = list(
            filter(lambda item: tarea_a_buscar in item["nombre"].lower(), self.tareas)
        )
        print("==================================================")

        if not filtered_list:
            print("No se encontraron coincidencias.")
            print("==================================================")

        else:
            for dict in filtered_list:
                print(dict["nombre"])
                print("\n")
