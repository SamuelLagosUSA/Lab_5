from collections import deque

def dividir_y_mostrar_cola(cola):
    mitad = len(cola) // 2

    primera_mitad = deque()
    segunda_mitad = deque()

    for i in range(mitad):
        primera_mitad.append(cola.popleft())

    for i in range(len(cola)):
        segunda_mitad.appendleft(cola.popleft()) 

    print("Primera mitad (ascendente):")
    while primera_mitad:
        print(primera_mitad.popleft())

    print("\nSegunda mitad (descendente):")
    while segunda_mitad:
        print(segunda_mitad.popleft())

cola = deque([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

dividir_y_mostrar_cola(cola)
