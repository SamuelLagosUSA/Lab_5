class Abogado:
    def __init__(self, identificacion, nombre):
        self.identificacion = identificacion
        self.nombre = nombre
        self.expedientes = []

    def asignar_expediente(self, expediente):
        if len(self.expedientes) < 5:
            self.expedientes.append(expediente)

class Expediente:
    def __init__(self, numero, fecha):
        self.numero = numero
        self.fecha = fecha

abogado1 = Abogado(1, "Abogado 1")
abogado2 = Abogado(2, "Abogado 2")
abogado3 = Abogado(3, "Abogado 3")

expedientes = [
    Expediente(101, "2023-09-01"),
    Expediente(102, "2023-09-02"),
    Expediente(103, "2023-09-03"),
    Expediente(104, "2023-09-04"),
    Expediente(105, "2023-09-05"),
    Expediente(106, "2023-09-06"),
    Expediente(107, "2023-09-07"),
    Expediente(108, "2023-09-08"),
    Expediente(109, "2023-09-09"),
    Expediente(110, "2023-09-10"),
]

for expediente in expedientes:
    if len(abogado1.expedientes) < 5:
        abogado1.asignar_expediente(expediente)
    elif len(abogado2.expedientes) < 5:
        abogado2.asignar_expediente(expediente)
    else:
        abogado3.asignar_expediente(expediente)


def mostrar_abogados(abogados):
    for abogado in abogados:
        print(f"Abogado: {abogado.nombre}, ID: {abogado.identificacion}")
        print("Expedientes:")
        for expediente in abogado.expedientes:
            print(f"- Expediente: {expediente.numero}, Fecha: {expediente.fecha}")
        print()

abogados = [abogado1, abogado2, abogado3]
mostrar_abogados(abogados)
