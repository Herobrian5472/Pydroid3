print("Bienvenido al operador matemático básico, primero elija dos números para operar.\n")

def sumar(a, b):
    print("Resultado:", a + b)

def restar(a, b):
    print("Resultado:", a - b)

def multiplicar(a, b):
    print("Resultado:", a * b)

def dividir(a, b):
    if b != 0:
        print("Resultado:", a / b)
    else:
        print("No se puede dividir por cero.")

while True:
    try:
        valor_1 = float(input("Primer valor: "))
        valor_2 = float(input("Segundo valor: "))
    except ValueError:
        print("Por favor ingresá solo números.")
        continue

    print(f"\nLos valores elegidos son {valor_1} y {valor_2}, ¿Qué desea hacer?")
    print("""1) Sumar
2) Restar
3) Multiplicar
4) Dividir
5) Salir""")

    operacion = input("Elija una opción (1 a 5): ")

    if operacion == "1":
        sumar(valor_1, valor_2)
    elif operacion == "2":
        restar(valor_1, valor_2)
    elif operacion == "3":
        multiplicar(valor_1, valor_2)
    elif operacion == "4":
        dividir(valor_1, valor_2)
    elif operacion == "5":
        print("¡Hasta la próxima!")
        break
    else:
        print("Opción inválida.")