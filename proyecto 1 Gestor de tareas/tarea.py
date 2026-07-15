class Tarea:
    _contador_ids = 1

    def __init__(self, nombre_tarea):
        self.id = Tarea._contador_ids
        Tarea._contador_ids += 1
        self.nombre_tarea = nombre_tarea
        self.estado_tarea = "pendiente"
        self.dict_info = {
            "id": self.id,
            "nombre": self.nombre_tarea,
            "estado": self.estado_tarea,
        }
