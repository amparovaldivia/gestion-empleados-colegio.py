
#para que se puedan ocupar las funciones, clases constantes de cualquier modulo que se necesite, osea empleados necesita funciones de un controlador, importa el controlador pero al controlador no hay que avisarle que lo van a ocupar tiene la puerta abierta,
# entonces importo la carpeta.modulo  
def buscar_empleado(datos_empleados,nombre):
    return datos_empleados.get(nombre)

def agregar_empleado(datos_empleados,nombre,salario,fecha_ingreso):
    datos_empleados[nombre] = {
        'salario': salario,
        'fecha_ingreso': fecha_ingreso.strftime('%Y-%m-%d')
    }
    return datos_empleados

def borrar_empleado(datos_empleados,nombre):
    nombre = buscar_empleado(datos_empleados,nombre)
    try:
        datos_empleados.remove(nombre)
    except:
        print('no es posible borrar el nombre')
    return datos_empleados



import json

# datos en memoria, diccionario.
empleados = {
    'amparo': {'salario': 1500000, 'fecha_ingreso': '2022-12-05'},
    'princesa_zafiro': {'salario': 1700000, 'fecha_ingreso': '2022-12-04'}
}

print(" guardar")
# abrir o crear el archivo en modo Escritura 'w'
with open('datos_colegio.json', 'w') as archivo:
    # json.dump(datos, donde_guardar, indentacion)
    json.dump(empleados, archivo, indent=4)
    print("¡Archivo 'datos_colegio.json' creado con éxito!")

print("\n leer")
# abrir el archivo en modo Lectura ('r')
with open('datos_colegio.json', 'r') as archivo:
    # json.load(archivo_a_leer)
    datos_recuperados = json.load(archivo)
    
    # mostrar lo leido para probar.
    print("Datos leídos del disco duro:")
    print(datos_recuperados)
    
    # para probar acceder a un dato específico
    print(f"\nSueldo de Amparo recuperado: ${datos_recuperados['amparo']['salario']}")