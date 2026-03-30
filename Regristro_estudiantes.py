# Crear diccionario
estudiantes = {}

# Agregar datos
for i in range(3):
    nombre = input("Ingrese el nombre del estudiante: ")
    nota = input("Ingrese la nota: ")
    estudiantes[nombre] = nota

# Mostrar información
print("\nLista de estudiantes:")
for nombre, nota in estudiantes.items():
    print(nombre, ":", nota)

# Buscar estudiante
buscar = input("\nIngrese el nombre a buscar: ")
if buscar in estudiantes:
    print("La nota es:", estudiantes[buscar])
else:
    print("Estudiante no encontrado")

# Eliminar estudiante
eliminar = input("\nIngrese el nombre a eliminar: ")
if eliminar in estudiantes:
    del estudiantes[eliminar]
    print("Estudiante eliminado")
else:
    print("No existe ese estudiante")

# Mostrar lista final
print("\nLista final:")
for nombre, nota in estudiantes.items():
    print(nombre, ":", nota)
