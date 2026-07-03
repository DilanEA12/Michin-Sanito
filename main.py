from funcionUno import validar_credenciales
from funcionDos import crear_paciente
from funcionTres import clasificar_costo

print("Bienvenido a Michin Sanito")
print("**************************")

nombre = input("Digita tu nombre: ")
contraseña = input("Digita tu contraseña: ")

resultado = validar_credenciales(3,nombre,contraseña)

if (resultado):
    id = int(input("Digita el id: "))
    nombre = input("Digita el nombre de la mascota: ")
    raza = input("Digita la raza: ")
    edad = int(input("Digita la edad: "))
    diagnostico = input("Digita el diagnostico: ")
    costo_servicio = int(input("Digita el costo del servicio: "))

    paciente = crear_paciente(id, nombre, raza, edad, diagnostico, costo_servicio)

    clasificacion = clasificar_costo(costo_servicio)
    print(f"Tu costo fue de {costo_servicio} y es considerado como {clasificacion}")



