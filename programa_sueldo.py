# Programa para calcular el sueldo semanal de N trabajadores
# y el total pagado por la empresa

print("=== CÁLCULO DE NÓMINA SEMANAL ===")

# Pedir datos generales
n_trabajadores = int(input("Ingrese el número de trabajadores: "))
tarifa_hora = float(input("Ingrese el pago por hora: "))

total_empresa = 0

# Procesar cada trabajador
for i in range(1, n_trabajadores + 1):

    print(f"\n--- Trabajador {i} ---")

    nombre = input("Ingrese el nombre del trabajador: ")

    dias_trabajados = int(
        input(f"¿Cuántos días trabajó {nombre}? ")
    )

    horas_totales = 0

    # Registrar las horas de cada día
    for dia in range(1, dias_trabajados + 1):

        horas = float(
            input(f"Horas trabajadas el día {dia}: ")
        )

        # Evitar horas negativas
        if horas < 0:
            print("Las horas no pueden ser negativas.")
            horas = 0

        horas_totales += horas

    # Calcular sueldo semanal
    sueldo = horas_totales * tarifa_hora

    print(f"Horas totales de {nombre}: {horas_totales}")
    print(f"Sueldo semanal de {nombre}: ${sueldo:.2f}")

    # Acumular el pago de la empresa
    total_empresa += sueldo

# Mostrar resultado final
print("\n=== RESUMEN FINAL ===")
print(f"Total pagado por la empresa: ${total_empresa:.2f}")