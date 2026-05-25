
import pyfiglet
titulo = pyfiglet.Figlet_format("Damian")
print(titulo)




# Verificacion de acceso de empleados

# Tupla con los empleados autorizados
empleados = ("Ana", "Carlos", " Luis", "Marta", "Sofía")

# Mensaje de Bienvenida
print("Verificacion de acceso al sistema:)")

# nombre del usuario
nombre = input("Ingrese su nombre:")

# Verificación si el nombre esta dentro
if nombre in empleados:
    print("Acceso concedido, Bienvenido", nombre)
else:
    print("Acceso denegado, Usuario no encontrado")