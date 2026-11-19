def grado_ingreso_alto(ingreso):
    if ingreso <= 8000: return 0.0
    elif 8000 < ingreso < 20000: return (ingreso - 8000) / 12000.0
    return 1.0

def grado_buen_historial(puntaje):
    if puntaje <= 550: return 0.0
    elif 550 < puntaje < 720: return (puntaje - 550) / 170.0
    return 1.0

print("=== EVALUADOR DIFUSO DE RIESGO CREDITICIO ===")
ingreso = float(input("Ingresa el sueldo mensual del solicitante ($): "))
buro = int(input("Ingresa el puntaje en Buró de Crédito (400 - 800): "))

mu_ingreso = grado_ingreso_alto(ingreso)
mu_historial = grado_buen_historial(buro)

print(f"\nGrado Ingreso Alto: {mu_ingreso:.2f} | Grado Buen Historial: {mu_historial:.2f}")
print(f"Aprobación estricta (AND difuso): {min(mu_ingreso, mu_historial) * 100:.1f}%")
print(f"Aprobación flexible (OR difuso):  {max(mu_ingreso, mu_historial) * 100:.1f}%")