from datetime import datetime
def calcular_antiguedad(fecha_ingreso):
    # Objetos datetime
    fecha_hoy = datetime.now()           
    antiguedad = fecha_hoy - fecha_ingreso 
    print(type(antiguedad)) 
# Salida: class 'datetime.timedelta'

# El objeto 'timedelta' tiene sus propios atributos
    print(antiguedad.days)    # da solo los días completos
    print(antiguedad.seconds) # da los segundos que sobran
# Convertir los DÍAS totales a AÑOS
    # se usa para división entera, quita los decimales
    antiguedad_en_anios = antiguedad.days // 365
    
    return antiguedad_en_anios