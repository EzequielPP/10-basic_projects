import json

from book import Book


class System:

    def __init__(self):
        self.book_list = []
        self.load_books()

    def print_raya(self):
        print("======================================================")

    def save_book(self):

        with open("books.json", mode="w") as jsonfile:
            json.dump(self.book_list, jsonfile, indent=4)

    def load_books(self):
        try:
            with open("books.json", newline="") as jsonfile:
                self.book_list = json.load(jsonfile)

            if self.book_list:
                max_id = max(book["id"] for book in self.book_list)
                Book._id_counter = max_id + 1
        except (FileNotFoundError, json.JSONDecodeError):
            self.book_list = []

    def view_books(self):
        if self.book_list:
            for book in self.book_list:
                self.print_raya()
                print(f"ID: {book['id']}\n")
                print(f"Titulo: {book['title']}")
                print(f"Autor: {book['author']}")
                print(f"Año: {book['release_date']}\n")
                print(f"Copias: {book['copies']}")
                print(f"Disponibles: {book['available_copies']}\n")
        else:
            self.print_raya()
            print("No hay libros registrados.")
            self.print_raya()

    def add_books(self):

        everything_correct = True

        while everything_correct:
            title_to_add = input("Introduzca el titulo del libro a agregar: ")
            if title_to_add == "":
                self.print_raya()
                print("El titulo debe contener caracteres!")
                self.print_raya()
                continue

            author_to_add = input("Introduzca el autor del libro: ")
            if author_to_add == "":
                self.print_raya()
                print("El autor debe contener caracteres!")
                self.print_raya()
                continue

            try:
                year_to_add = int(input("Introduzca el año del libro: "))
                if year_to_add < 0:
                    self.print_raya()

                    print(
                        "Usted esta en un planeta donde los años son negativos? intentelo de nuevo!"
                    )
                    self.print_raya()
                    continue

                if year_to_add > 2026:
                    self.print_raya()
                    print("Ese libro viene del futuro? Ingrese un año valido!")
                    self.print_raya()

                    continue

                copies_to_add = int(
                    input("Introduzca la cantidad de copias del libro: ")
                )
                if copies_to_add < 0:
                    self.print_raya()
                    print("No tienes libros! valor negativo, intente de nuevo!")
                    self.print_raya()

                    continue

            except ValueError:
                self.print_raya()
                print("Introduzca un numero valido!")
                self.print_raya()

                continue

            book = Book(
                title=title_to_add,
                author=author_to_add,
                release_date=year_to_add,
                copies=copies_to_add,
                available_copies=copies_to_add,
            )

            self.book_list.append(book.Book_dict())
            self.save_book()

            everything_correct = False

    def look_for_book(self):

        user_book = input("Introduzca el titulo del libro a buscar: ").lower()
        if user_book != "":
            found_books = list(
                filter(lambda item: user_book in item["title"].lower(), self.book_list)
            )

            for item in found_books:
                print(item["title"])
        else:
            print("Introduzca un nombre valido! No titulo vacio!")

    def borrow_book(self):
        try:
            user_id = int(input("Introduzca el numero de id del libro a prestar: "))
            not_found = True
            for dict1 in self.book_list:
                if dict1["id"] == user_id:
                    not_found = False
                    if dict1["available_copies"] > 0:
                        dict1["available_copies"] -= 1
                        self.print_raya()
                        print("Libro prestado! que lo disfrute!")
                        self.print_raya()
                        self.save_book()

                    else:
                        print("No quedan copias para prestar!")

            if not_found:
                print("No se han encontrado libros con ese ID, intente uno diferente!")

        except ValueError:
            print("Porfavor introduzca un numero valido!")

    def return_book(self):
        try:
            user_id = int(input("Introduzca el numero de id del libro a devolver: "))
            not_found = True
            for dict1 in self.book_list:
                if dict1["id"] == user_id:
                    not_found = False
                    if dict1["copies"] == dict1["available_copies"]:
                        print("Ya este libro ha llegado al numero maximo de copias!")
                    else:
                        dict1["available_copies"] += 1
                        self.print_raya()
                        print(
                            "Gracias por devolver el libro, espero lo haya disfrutado!"
                        )
                        self.print_raya()
                        self.save_book()

            if not_found:
                print("No se han encontrado libros con ese ID, intente uno diferente!")

        except ValueError:
            print("Porfavor introduzca un ID valido!")

    def edit_book(self):
        print("===== EDITAR LIBRO =====\n")
        try:
            user_id = int(input("Ingrese el id del libro a editar: "))
            not_found = True
            for dict1 in self.book_list:
                if dict1["id"] == user_id:
                    not_found = False
                    print("Libro encontrado:")
                    print(f"Titulo: {dict1['title']}")
                    print(f"Autor: {dict1['author']}")
                    print(f"Año: {dict1['release_date']}")

                    print("Que desdea editar?\n")
                    print("1. titulo")
                    print("2. Autor")
                    print("3. Año")
                    print("4. Cantidad de copias\n")

                    using = True
                    while using:
                        try:
                            choosed_option = int(input("Seleccione una opcion: "))

                            match choosed_option:
                                case 1:
                                    new_title = input("Nuevo titulo: ")
                                    if new_title == "":
                                        print("Debe ingresar un titulo!")
                                    else:
                                        dict1["title"] = new_title
                                        print("Titulo actualizado correctamente!")
                                        self.save_book()
                                        break
                                case 2:
                                    new_author = input("Nuevo autor: ")
                                    if new_author == "":
                                        print("Debe ingresar un autor!")
                                    else:
                                        dict1["author"] = new_author
                                        print("Autor actualizado correctamente!")
                                        self.save_book()
                                        break
                                case 3:
                                    try:
                                        new_year = int(input("Nuevo Año: "))
                                        if new_year < 0 or new_year > 2026:
                                            print("Debe ingresar un año valido!")
                                        else:
                                            dict1["release_date"] = new_year
                                            print("Año actualizado correctamente!")
                                            self.save_book()
                                            break
                                    except ValueError:
                                        print("Introduzca un numero valido")
                                case 4:
                                    try:
                                        new_copies = int(
                                            input("Nueva cantidad de copias: ")
                                        )
                                        borrowed = (
                                            dict1["copies"] - dict1["available_copies"]
                                        )
                                        if new_copies < borrowed:
                                            print(
                                                "No puede cambiar las copias hasta que las prestadas vuelvan al sistema!"
                                            )
                                            break
                                        else:

                                            dict1["copies"] = new_copies
                                            dict1["available_copies"] = (
                                                dict1["copies"] - borrowed
                                            )
                                            print("Copias actualizadas correctamente!")
                                            self.save_book()
                                            break
                                    except ValueError:
                                        print("Introduzca un numero valido")
                                case _:
                                    print("Ingrese una opcion del menu!")

                        except ValueError:
                            print("Ingrese un numero correcto porfavor!")

                    self.save_book()

            if not_found:
                print("No se han encontrado libros con ese ID, intente uno diferente!")

        except ValueError:
            print("Porfavor introduzca un ID valido!")

    # ==============================================================================================
    def delete_book(self):
        try:
            user_id = int(input("Introduzca el numero de id del libro a eliminar: "))
            not_found = True
            for i, dict1 in enumerate(self.book_list):
                if dict1["id"] == user_id:
                    not_found = False
                    self.book_list.pop(i)
                    self.print_raya()
                    print("Se ha eliminado correctamente el libro")
                    self.print_raya()
                    self.save_book()

            if not_found:
                print("No se han encontrado libros con ese ID, intente uno diferente!")

        except ValueError:
            print("Porfavor introduzca un ID valido!")
