import random

GENES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789"
TAM_POBLACION = 80
TASA_MUTACION = 0.08

print("=== ALGORITMO GENÉTICO: EVOLUCIÓN DE TEXTO ===")
OBJETIVO = input("Escribe una palabra o frase corta objetivo (solo letras/números): ").upper()

def crear_individuo():
    return "".join(random.choice(GENES) for _ in range(len(OBJETIVO)))

def calcular_fitness(ind):
    return sum(1 for a, b in zip(ind, OBJETIVO) if a == b)

def cruzar(p1, p2):
    punto = random.randint(1, max(1, len(OBJETIVO) - 1))
    hijo = p1[:punto] + p2[punto:]
    return "".join(random.choice(GENES) if random.random() < TASA_MUTACION else g for g in hijo)

poblacion = [crear_individuo() for _ in range(TAM_POBLACION)]

for gen in range(1, 1000):
    poblacion.sort(key=calcular_fitness, reverse=True)
    mejor = poblacion[0]
    if mejor == OBJETIVO:
        print(f"\n¡Meta alcanzada en la generación {gen}!: '{mejor}'")
        break
    if gen % 25 == 0 or gen == 1:
        print(f"Gen {gen:3d} | Mejor: '{mejor}' | Coincidencias: {calcular_fitness(mejor)}/{len(OBJETIVO)}")

    elite = poblacion[:15]
    nueva = elite[:]
    while len(nueva) < TAM_POBLACION:
        p1, p2 = random.sample(elite, 2)
        nueva.append(cruzar(p1, p2))
    poblacion = nueva