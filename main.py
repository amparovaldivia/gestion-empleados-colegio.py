from modulos.empleados import *
from modulos.beneficios import asignar_beneficio
from modulos.antiguedad import calcular_antiguedad
from datetime import datetime
empleados={
    'amparo':{'salario':1500000,'fecha_ingreso':'2022-12-05'},
    'princesa_zafiro':{'salario':1700000,'fecha_ingreso':'2022-12-04'},
    'von_patoven':{'salario':1500000,'fecha_ingreso':'2019-12-05'},
    'nana':{'salario':1200000,'fecha_ingreso':'2018-12-03'}
}
salario=0
print ('bienvenido a colegio')
nombre = input("A quien busca?")
empleado_buscado=buscar_empleado(empleados,nombre)
print (empleado_buscado)

if empleado_buscado:
    print(f"Encontrado: {empleado_buscado}")
else:
    print("El empleado no existe en el sistema.")
print ('Para agregar empleado ingrese los datos ')
while True:
    nombre=input('ingrese el nombre')
    if len(nombre) <=0:
        print('debe ingresar un nombre')
        continue
    if buscar_empleado(empleados,nombre) is not None:
        print('el usuario ya existe')
        continue
    break
# Pedir Salario 
while True:
    try:
        nuevo_salario = int(input("Ingrese el salario: "))
        break
    except ValueError:
        print("Error: Debe ingresar un número entero.")
while True:
    try:
        fecha_ingreso=input('ingrese la fecha de ingreso')
        fecha_ingreso = datetime.strptime(fecha_ingreso, "%Y-%m-%d")
        break
    except ValueError: 
        print ('la fecha ingresada no es correcta, el formato debe ser Año-Mes-Día (ej: 2022-12-05). Intente de nuevo.')
        continue



agregar_empleado(empleados,nombre,salario,fecha_ingreso)
    
print (empleados)
antiguedad=calcular_antiguedad(fecha_ingreso)
beneficios = asignar_beneficio(empleados[nombre],antiguedad)

print(f"Antigüedad: {antiguedad} años")
print("Beneficios correspondientes:")
for b in beneficios:
    print(f" - {b}")