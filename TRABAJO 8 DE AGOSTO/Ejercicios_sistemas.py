print("Gestion de turnos hospitalarios")

#Ingreso de datos:

nombre_completo = input("Ingrese su nombre completo: ")
dni = int(input("Ingrese su DNI: "))
edad = int(input("Ingrese su edad: "))
obra_social = str(input("¿Tiene obra social? Si/No ")).lower()
prioridad = int(input("¿Cual es su prioridad?: 1 = Emergencia, 2 = Urgente, 3 = Control "))

#Tipos de prioridades:

if prioridad == 1:
    turno = "Ingresa a guardia inmediatamente"
elif prioridad == 2:
    if obra_social == "si":
        turno = "Turno en menos de 24 horas"
    else:
        turno = "Turno en 48 horas"
elif prioridad == 3:
    if edad > 65:
        turno = "Turno preferencial en 72 horas"
        
    else:
        turno = "Turno normal en 7 dias"

#Imprime los datos:

print("Nombre completo: ", nombre_completo)
print("DNI: ", dni)
print("Edad: ", edad)
print("Prioridad: ", prioridad)
print("Turno: ", turno)
        
