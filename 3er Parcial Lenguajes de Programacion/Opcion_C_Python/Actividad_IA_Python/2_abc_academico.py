class AgenteAcademico:
    def __init__(self, materias_aprobadas):
        self.hechos = set(materias_aprobadas)
        self.reglas = [
            ({"Programacion I", "Matematicas Discretas"}, "Estructura de Datos"),
            ({"Estructura de Datos"}, "Lenguajes de Programacion"),
            ({"Bases de Datos", "Ingenieria de Software"}, "Desarrollo Web Integral")
        ]

    def razonar(self):
        disponibles = []
        for requisitos, objetivo in self.reglas:
            if requisitos.issubset(self.hechos) and objetivo not in self.hechos:
                disponibles.append(objetivo)
        return disponibles

print("=== AGENTE ASESOR DE INSCRIPCIÓN ===")
catalogo = ["Programacion I", "Matematicas Discretas", "Estructura de Datos", "Bases de Datos", "Ingenieria de Software"]
aprobadas = []

for mat in catalogo:
    if input(f"¿Ya aprobaste '{mat}'? (s/n): ").lower() == "s":
        aprobadas.append(mat)

alumno = AgenteAcademico(aprobadas)
print("\nMaterias acreditadas:", alumno.hechos)
sugerencias = alumno.razonar()
print("Materias recomendadas para inscribir:", sugerencias if sugerencias else "Ninguna disponible aún.")