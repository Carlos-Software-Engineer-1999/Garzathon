import random

objetos = [
    ("Laptop", 3, 40),
    ("Servidor Mini", 8, 85),
    ("Router Pro", 2, 25),
    ("Switch 24p", 5, 50),
    ("UPS Respaldo", 7, 65),
    ("Kit Sensores", 1, 20)
]

print("=== ALGORITMO GENÉTICO: PROBLEMA DE LA MOCHILA ===")
CAPACIDAD_MAX = int(input("Ingresa la capacidad máxima de peso de la mochila (ej. 12 a 20 kg): "))

def fitness_mochila(cromosoma):
    peso = sum(obj[1] for obj, g in zip(objetos, cromosoma) if g == 1)
    valor = sum(obj[2] for obj, g in zip(objetos, cromosoma) if g == 1)
    return valor if peso <= CAPACIDAD_MAX else 0

poblacion = [[random.randint(0, 1) for _ in objetos] for _ in range(40)]

for _ in range(50):
    poblacion.sort(key=fitness_mochila, reverse=True)
    nueva = poblacion[:8]
    while len(nueva) < 40:
        p1, p2 = random.sample(poblacion[:12], 2)
        corte = random.randint(1, len(objetos) - 1)
        hijo = p1[:corte] + p2[corte:]
        idx = random.randint(0, len(objetos) - 1)
        hijo[idx] = 1 - hijo[idx]
        nueva.append(hijo)
    poblacion = nueva

mejor = max(poblacion, key=fitness_mochila)
elegidos = [obj[0] for obj, g in zip(objetos, mejor) if g == 1]
peso_final = sum(obj[1] for obj, g in zip(objetos, mejor) if g == 1)

print("\nMejor combinación binaria:", mejor)
print("Equipo seleccionado:", elegidos)
print(f"Peso usado: {peso_final}/{CAPACIDAD_MAX} kg | Valor total óptimo: {fitness_mochila(mejor)} pts")