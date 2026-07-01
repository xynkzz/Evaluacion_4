
def validar_nombre(nombre):
    return len(nombre.strip()) > 0

def validar_edad(edad):
    try:
        valor = int(edad)
        return valor > 0
    except ValueError:
        return False

def validar_temperatura(temp):
    try:
        valor = float(temp)
        return 35.0 <= valor <= 42.0
    except ValueError:
        return False

def registrar_paciente(pacientes):
    nombre = input("Ingrese el nombre del paciente: ")
    edad_str = input("Ingrese la edad del paciente: ")
    temp_str = input("Ingrese la temperatura del paciente: ")

    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío ni ser solo espacios en blanco.")
        return
    if not validar_edad(edad_str):
        print("Error: La edad debe ser un número entero mayor que cero.")
        return
    if not validar_temperatura(temp_str):
        print("Error: La temperatura debe ser un número decimal entre 35.0 y 42.0.")
        return

    paciente = {
        "nombre": nombre.strip(),
        "edad": int(edad_str),
        "temperatura": float(temp_str),
        "estado_actualizado": False 
    }
    pacientes.append(paciente)
    print("¡Paciente registrado exitosamente!")

def buscar_paciente(pacientes, nombre_busqueda):
    for i in range(len(pacientes)):
        if pacientes[i]["nombre"] == nombre_busqueda:
            return i
    return -1

def eliminar_paciente(pacientes):
    nombre_eliminar = input("Ingrese el nombre del paciente a eliminar: ")
    posicion = buscar_paciente(pacientes, nombre_eliminar)
    
    if posicion != -1:
        pacientes.pop(posicion)
        print(f"Paciente '{nombre_eliminar}' eliminado correctamente.")
    else:
        print(f"El paciente '{nombre_eliminar}' no se encuentra en el sistema.")

def main():
    lista_pacientes = []
    while True:
        print("\n--- MENÚ ---")
        print("1. Registrar paciente")
        print("2. Buscar paciente")
        print("3. Eliminar paciente")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            registrar_paciente(lista_pacientes)
        elif opcion == "2":
            nombre = input("Ingrese el nombre a buscar: ")
            posicion = buscar_paciente(lista_pacientes, nombre)
            if posicion != -1:
                print(f"Paciente encontrado en la posición: {posicion}")
                print(f"Datos: {lista_pacientes[posicion]}")
            else:
                print("Paciente no encontrado en el sistema.")
        elif opcion == "3":
            eliminar_paciente(lista_pacientes)
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")
if __name__ == "__main__":
    main()
