def pertenencia_fria(temp):
    if temp <= 18: return 1.0
    elif 18 < temp < 24: return (24 - temp) / 6.0
    return 0.0

def pertenencia_templada(temp):
    if 20 < temp < 25: return (temp - 20) / 5.0
    elif 25 <= temp < 30: return (30 - temp) / 5.0
    return 0.0

def pertenencia_caliente(temp):
    if temp <= 26: return 0.0
    elif 26 < temp < 32: return (temp - 26) / 6.0
    return 1.0

print("=== CONTROLADOR DIFUSO DE VENTILADOR ===")
temp = float(input("Ingresa la temperatura actual de la habitación (°C): "))

mu_fria = pertenencia_fria(temp)
mu_templada = pertenencia_templada(temp)
mu_caliente = pertenencia_caliente(temp)

numerador = (mu_fria * 20) + (mu_templada * 55) + (mu_caliente * 95)
denominador = mu_fria + mu_templada + mu_caliente
velocidad = numerador / denominador if denominador != 0 else 0

print(f"\nGrados de pertenencia -> Fría: {mu_fria:.2f} | Templada: {mu_templada:.2f} | Caliente: {mu_caliente:.2f}")
print(f"Potencia difusa asignada al ventilador: {velocidad:.2f}%")