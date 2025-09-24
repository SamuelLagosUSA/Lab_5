class Nodo:
    def __init__(self, estacion):
        self.estacion = estacion
        self.siguiente = None

class ListaEstaciones:
    def __init__(self):
        self.inicio = None

    def agregar_estacion(self, estacion):
        nuevo = Nodo(estacion)
        if not self.inicio:
            self.inicio = nuevo
        else:
            actual = self.inicio
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def mostrar_ida(self):
        actual = self.inicio
        while actual:
            print(actual.estacion)
            actual = actual.siguiente

    def mostrar_regreso_recursivo(self, nodo):
        if nodo:
            self.mostrar_regreso_recursivo(nodo.siguiente)
            print(nodo.estacion)

recorrido = ListaEstaciones()
recorrido.agregar_estacion("Portal Norte")
recorrido.agregar_estacion("Calle 100")
recorrido.agregar_estacion("Calle 72")
recorrido.agregar_estacion("Calle 26")
recorrido.agregar_estacion("Las Aguas")

print("Recorrido de ida:")
recorrido.mostrar_ida()

print("Recorrido de regreso:")
recorrido.mostrar_regreso_recursivo(recorrido.inicio)