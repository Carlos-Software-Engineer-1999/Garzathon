class AgenteDiagnosticoRed:
    def __init__(self):
        self.base_conocimiento = set()

    def percibir(self, hechos):
        self.base_conocimiento.update(hechos)

    def inferir(self):
        nuevo = True
        while nuevo:
            nuevo = False
            if "sin_ping_router" in self.base_conocimiento and "cable_desconectado" in self.base_conocimiento:
                if "falla_capa_fisica" not in self.base_conocimiento:
                    self.base_conocimiento.add("falla_capa_fisica")
                    nuevo = True
            if "ping_router_ok" in self.base_conocimiento and "sin_acceso_web" in self.base_conocimiento:
                if "falla_dns_o_isp" not in self.base_conocimiento:
                    self.base_conocimiento.add("falla_dns_o_isp")
                    nuevo = True
            if "falla_dns_o_isp" in self.base_conocimiento:
                if "accion_reiniciar_modem" not in self.base_conocimiento:
                    self.base_conocimiento.add("accion_reiniciar_modem")
                    nuevo = True

    def actuar(self):
        self.inferir()
        print("\nBase de conocimiento inferida:", self.base_conocimiento)
        if "accion_reiniciar_modem" in self.base_conocimiento:
            return "DIAGNÓSTICO: Problema de DNS/Proveedor. Acción -> Reiniciar módem o cambiar DNS a 8.8.8.8."
        elif "falla_capa_fisica" in self.base_conocimiento:
            return "DIAGNÓSTICO: Falla física. Acción -> Conectar el cable Ethernet o revisar tarjeta de red."
        return "DIAGNÓSTICO: Conexión estable y funcionando."

print("=== AGENTE EXPERTO DE DIAGNÓSTICO DE RED ===")
hechos_usuario = []
if input("¿Hay respuesta de ping al router? (s/n): ").lower() == "s":
    hechos_usuario.append("ping_router_ok")
else:
    hechos_usuario.append("sin_ping_router")

if input("¿El cable de red está desconectado? (s/n): ").lower() == "s":
    hechos_usuario.append("cable_desconectado")

if input("¿Tienes problemas para abrir páginas web? (s/n): ").lower() == "s":
    hechos_usuario.append("sin_acceso_web")

agente = AgenteDiagnosticoRed()
agente.percibir(hechos_usuario)
print(agente.actuar())