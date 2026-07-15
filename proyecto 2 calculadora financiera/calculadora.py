from menu import Menu

menu = Menu()


class Calculadora:
    def obtener_valores(self):
        try:
            capital_inicial_prestamo = int(
                input("Porfavor ingrese el monto inicial/prestamo: ")
            )
            tasa_interes_anual = int(
                input("Porfavor ingrese el monto de la tasa de interes anual: ")
            )
            tiempo = int(input("Porfavor ingrese el tiempo en anios: "))
        except ValueError:
            menu.print_raya()
            print("Porfavor introduzca valores numericos!")
            menu.print_raya()
            capital_inicial_prestamo, tasa_interes_anual, tiempo = 0, 0, 0

        return (capital_inicial_prestamo, tasa_interes_anual, tiempo)

    def interes_simple_calculo(self):
        valores = self.obtener_valores()
        if valores[0] > 0:
            interes_s = valores[0] * (valores[1] / 100) * valores[2]
            monto_final = valores[0] + interes_s
            return (valores[0], interes_s, monto_final)
        else:
            menu.print_raya()
            print("Fallo al introducir valor incorrecto, intente de nuevo.")
            menu.print_raya()

    def interes_compuesto(self):
        valores = self.obtener_valores()
        r_decimal = valores[1] / 100
        if valores[0] > 0:
            monto_final_compuesto = valores[0] * ((1 + r_decimal) ** valores[2])
            ganancia_obtenida = monto_final_compuesto - valores[0]
            print(f"Ganancia obtenida: {ganancia_obtenida:2f}")
            print(f"Monto final: {monto_final_compuesto:.2f}")
        else:
            menu.print_raya()
            print("Valores incorrectos")
            menu.print_raya()

    def ahorro_mensual(self):
        try:
            ahorro_por_mes = int(input("Cuanto ahorraras cada mes?: "))
            cantidad_meses = int(input("Durante cuantos meses?: "))
            ahorro = ahorro_por_mes
            for i in range(cantidad_meses):
                print(f"Mes {i + 1} -> RD${ahorro}")
                ahorro += ahorro_por_mes
        except ValueError:
            menu.print_raya()
            print("Introduzca un numero correcto!")
            menu.print_raya()

    def prestamo(self):
        try:
            valores = self.interes_simple_calculo()
            print(f"Prestamo: RD${valores[0]}")
            print(f"Interes a pagar: RD${valores[1]}")
            print(f"Total a pagar: RD${valores[2]}")
        except TypeError:
            pass

    def interes_simple(self):
        try:
            valores = self.interes_simple_calculo()
            print(f"Interes generado: RD${valores[1]}")
            print(f"monto final: RD${valores[2]}")
        except TypeError:
            pass
