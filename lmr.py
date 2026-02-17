class HistorialDeploys:
    def _init_(self):
        self.pila_versiones = []  

    
    def esta_vacia(self):
        return len(self.pila_versiones) == 0


    def desplegar_version(self, version: str):
        self.pila_versiones.append(version)
        print(f"Deploy realizado: {version}")

    
    def version_actual(self):
        if self.esta_vacia():
            print("No hay versiones desplegadas.")
            return
        print(f" Versión actual en producción: {self.pila_versiones[-1]}")

    
    def rollback(self):
        if self.esta_vacia():
            print("No se puede hacer rollback: no hay versiones.")
            return
        retirada = self.pila_versiones.pop()
        print(f"Rollback: se retiró {retirada}")
        if not self.esta_vacia():
            print(f"Ahora quedó activa: {self.pila_versiones[-1]}")
        else:
            print("No quedó ninguna versión activa.")

    
    def buscar_version(self, version: str):
        if self.esta_vacia():
            print("Historial vacío, no hay nada que buscar.")
            return

        
        for distancia, v in enumerate(reversed(self.pila_versiones), start=0):
            if v == version:
                print(f"Encontrada: {version} (a {distancia} niveles del tope).")
                return
        print(f"No se encontró la versión: {version}")

    def mostrar_historial(self):
        if self.esta_vacia():
            print("📭 Historial vacío.")
            return

        print("\nHistorial (PILA - tope primero):")
        for v in reversed(self.pila_versiones):
            print("stack", v)

        print("\nHistorial en orden de despliegue:")
        for i, v in enumerate(self.pila_versiones, start=1):
            print(f"{i}. {v}")



hist = HistorialDeploys()

while True:
    print("\n--- SISTEMA DEVOPS: HISTORIAL DE DEPLOYS (PILA - LIFO) ---")
    print("1) Deploy nueva versión (PUSH)")
    print("2) Rollback (POP)")
    print("3) Ver versión actual (TOP)")
    print("4) Ver si está vacío (IsEmpty)")
    print("5) Buscar versión (Búsqueda)")
    print("6) Mostrar historial")
    print("7) Salir")

    op = input("Elige una opción: ").strip()

    if op == "1":
        version = input("Versión (ej: v1.3.0): ").strip()
        hist.desplegar_version(version)

    elif op == "2":
        hist.rollback()

    elif op == "3":
        hist.version_actual()

    elif op == "4":
        print("Historial vacío." if hist.esta_vacia() else "❌ Hay versiones registradas.")

    elif op == "5":
        version = input("Versión a buscar: ").strip()
        hist.buscar_version(version)

    elif op == "6":
        hist.mostrar_historial()

    elif op == "7":
        print("Saliendo del sistema.")
        break

    else:
        print("Opción inválida.")