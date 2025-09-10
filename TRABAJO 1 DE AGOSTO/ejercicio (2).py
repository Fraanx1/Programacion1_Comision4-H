#EJERCICIO BUCLE "FOR"

abc = "abcdefghijklmnopqrstuvwxyz"

cantidad = 5
for bucle in range(cantidad):
    corrimiento = int(input("Ingrese el corrimiento del mensaje: "))
    mensaje = input("Ingrese el mensaje: ")

    resultado = ""

    # Se busca la posición de la letra y se aplica el corrimiento
    for letra in mensaje:
        if letra in abc:
            posicion = abc.index(letra)
            nueva_posicion = (posicion + corrimiento) % 26
            nueva_letra = abc[nueva_posicion]
            resultado += nueva_letra
        else:
            resultado += letra

    print("Mensaje cifrado:", resultado)
