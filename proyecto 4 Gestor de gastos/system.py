import csv
import json
from datetime import datetime


class System:

    def __init__(self):
        self.next_id = 1
        self.expenses = []
        self.load_expenses()

    @staticmethod
    def valid_date(texto, formato="%d/%m/%Y"):
        try:
            datetime.strptime(texto, formato)
            return True
        except ValueError:
            return False

    def print_raya(self):
        print("================================================================")

    def save_expense(self):
        with open("expenses.json", mode="w") as json_file:
            json.dump(self.expenses, json_file, indent=4)

    def load_expenses(self):
        try:
            with open("expenses.json", newline="") as json_file:
                self.expenses = json.load(json_file)

            if self.expenses:
                self.next_id = max(item["id"] for item in self.expenses) + 1
            else:
                self.next_id = 1

        except (FileNotFoundError, json.JSONDecodeError):
            self.expenses = []

    def add_expense(self):
        while True:
            new_description = input("Introduzca una descripcion: ")
            new_category = input("Ingrese la categoria: ").lower()

            if new_description == "" or new_category == "":
                print("Porfavor no deje ningun campo vacio")
                continue

            try:
                new_amount = int(input("Ingrese el monto: "))
                if new_amount <= 0:
                    print("Porfavor ingrese un numero mayor a 0!")
                    continue
            except ValueError:
                print("Porfavor introduzca un numero valido!")
                continue

            new_date = input("Introduzca la fecha en formato (dd/mm/aaaa): ")
            if not self.valid_date(new_date):
                print("Introduzca una fecha en el formato deseado!")
                continue

            expense = {
                "id": self.next_id,
                "description": new_description,
                "category": new_category,
                "amount": new_amount,
                "date": new_date,
            }

            self.expenses.append(expense)
            self.save_expense()
            print("Gasto añadido correctamente!")
            self.next_id += 1
            break

    def view_expenses(self):
        if self.expenses:
            for exp_dict in self.expenses:
                self.print_raya()
                print(f"ID: {exp_dict['id']}\n")
                print(f"Descripcion: {exp_dict['description'].capitalize()}\n")
                print(f"Categoria: {exp_dict['category']}\n")
                print(f"Monto: RD${exp_dict['amount']}\n")
                print(f"Fecha: {exp_dict['date']}\n")
        else:
            print("No tienes gastos! urraa!")

    def look_for_expense(self):
        if self.expenses:
            user_input = input("Ingrese la descripcion del gasto: ").lower()
            filtered_list = list(
                filter(
                    lambda item: user_input in item["description"].lower(),
                    self.expenses,
                )
            )

            if user_input == "":
                print("Ha dejado el campo vacio!")

            if not filtered_list:
                self.print_raya()
                print("No se ha encontrado nada con esa descripcion!")
                self.print_raya()
            else:
                for exp_dict in filtered_list:
                    print(
                        f"Id: {exp_dict['id']}. {exp_dict['description']}, Monto: RD${exp_dict['amount']}"
                    )
        else:
            print("No existe ningun gasto aun, intenta agregar uno!")

    def delete_expense(self):
        if self.expenses:
            try:
                user_input = int(input("Introduzca el id del gasto a eliminar: "))
                found = False
                for index, item in enumerate(self.expenses):
                    if item["id"] == user_input:
                        found = True
                        self.expenses.pop(index)
                        self.save_expense()

                if found == False:
                    self.print_raya()
                    print("No se ha encontrado un gasto con ese Id, intente otro!")
                    self.print_raya()

            except ValueError:
                self.print_raya()
                print("Por favor introduzca un numero valido")
                self.print_raya()
        else:
            print("No existe ningun gasto aun, intenta agregar uno!")

    def edit_expense(self):
        if self.expenses:
            print("===== EDITAR LIBRO =====\n")
            try:
                user_id = int(input("Ingrese el id del gasto a editar: "))
                not_found = True
                for dict1 in self.expenses:
                    if dict1["id"] == user_id:
                        not_found = False
                        print("Gasto encontrado:")
                        print(f"Descripcion: {dict1['description']}")
                        print(f"Categoria: {dict1['category']}")
                        print(f"Cantidad: {dict1['amount']}")
                        print(f"Fecha: {dict1['date']}")

                        print("Que desdea editar?\n")
                        print("1. Descripcion")
                        print("2. Categoria")
                        print("3. Cantidad")
                        print("4. Fecha\n")

                        using = True
                        while using:
                            try:
                                choosed_option = int(input("Seleccione una opcion: "))

                                match choosed_option:
                                    case 1:
                                        new_description = input("Nueva descripcion: ")
                                        if new_description == "":
                                            print("Debe ingresar una descripcion!")
                                        else:
                                            dict1["description"] = new_description
                                            print("Gasto actualizado correctamente!")
                                            self.save_expense()
                                            break
                                    case 2:
                                        new_category = input("Nueva Categoria: ")
                                        if new_category == "":
                                            print("Debe ingresar una categoria!")
                                        else:
                                            dict1["category"] = new_category
                                            print(
                                                "Categoria actualizado correctamente!"
                                            )
                                            self.save_expense()
                                            break
                                    case 3:
                                        try:
                                            new_amount = int(
                                                input("Nueva Cantidad: RD$")
                                            )
                                            if new_amount < 0:
                                                print(
                                                    "Debe ingresar una cantidad valida!"
                                                )
                                            else:
                                                dict1["amount"] = new_amount
                                                print(
                                                    "Cantidad actualizado correctamente!"
                                                )
                                                self.save_expense()
                                                break
                                        except ValueError:
                                            print("Introduzca un numero valido")
                                    case 4:
                                        try:
                                            new_date = input(
                                                "Introduzca la fecha en formato (dd/mm/aaaa): "
                                            )

                                            if not self.valid_date(new_date):
                                                print(
                                                    "Introduzca una fecha en el formato deseado!"
                                                )
                                                continue
                                            else:
                                                dict1["date"] = new_date
                                                self.save_expense()
                                                print("Fecha actualizada correctamente")
                                                break
                                        except ValueError:
                                            print("Introduzca un numero valido")
                                    case _:
                                        print("Ingrese una opcion del menu!")

                            except ValueError:
                                print("Ingrese un numero correcto porfavor!")

                        self.save_expense()

                if not_found:
                    print(
                        "No se han encontrado gastos con ese ID, intente uno diferente!"
                    )

            except ValueError:
                print("Porfavor introduzca un ID valido!")
        else:
            print("No existe ningun gasto aun, intenta agregar uno!")

    def show_statistic(self):
        if self.expenses:
            same_category = []
            for dict1 in self.expenses:
                for key, value in dict1.items():
                    if key == "category":
                        if dict1[key] not in same_category:
                            same_category.append(value)

            total_amount = 0
            user_choice = input(
                "Quieres ver todos los gastos totales por categoria? (Y/N): "
            ).lower()
            print("\n")

            max_amount = 0
            min_amount = 0
            expensive_category_amount = 0

            for category in same_category:
                total_per_category = 0
                for dict1 in self.expenses:
                    if dict1["amount"] > max_amount:
                        max_amount = dict1["amount"]

                    if dict1["amount"] < max_amount:
                        min_amount = dict1["amount"]

                    if max_amount == dict1["amount"]:
                        expensive = dict1["description"]
                        max_date = dict1["date"]

                    if min_amount == dict1["amount"]:
                        cheap = dict1["description"]
                        min_date = dict1["date"]

                    if category == dict1["category"]:
                        total_per_category += dict1["amount"]
                        total_amount += dict1["amount"]

                    if total_per_category > expensive_category_amount:
                        expensive_category_amount = total_per_category
                        expensive_category = dict1["category"]

                if user_choice == "y":
                    print(f"{category.capitalize()}: \n")
                    print(f"RD$ {total_per_category} \n")
                    self.print_raya()
                    print("\n")

            self.print_raya()
            total_expenses = len(self.expenses)
            average = total_amount / total_expenses
            print(f"El total de todos los gastos es: RD${total_amount}")
            print(f"Cantidad de gastos: {total_expenses}")
            print(f"EL promedio es: RD${round(average, 2)}")
            print(
                f"El gasto mas caro fue: {expensive} por RD${max_amount} en {max_date}"
            )
            print(f"El gasto mas barato fue: {cheap} por RD${min_amount} en {min_date}")
            print(
                f"La catergoria mas cara es: {expensive_category.capitalize()} por RD${expensive_category_amount}"
            )
            self.print_raya()

        else:
            print("No existe ningun gasto aun, intenta agregar uno!")

    def export_to_csv(self):
        with open("gastos.csv", "w", newline="", encoding="utf-8") as csv_file:
            header_names = ["id", "description", "category", "amount", "date"]
            writer = csv.DictWriter(csv_file, fieldnames=header_names)

            writer.writeheader()
            writer.writerows(self.expenses)
            print("Realizado sin problemas!")
