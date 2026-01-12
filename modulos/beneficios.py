
def asignar_beneficio(datos_empleados,antiguedad):
    beneficios = []
    
    # Más de 5 años
    if antiguedad > 5:
        beneficios.append("Días adicionales de vacaciones")
    
    # Más de 3 años (ojo, usamos IF, no ELIF, porque puede ganar ambos)
    if antiguedad > 3:
        beneficios.append("Bono Anual")
        
    if not beneficios:
        beneficios.append("Sin beneficios por antigüedad")
    datos_empleados['beneficios']=beneficios
    # agregar por referencia eso lo puedo hacer pasandole la lista como parametro, ese valor cambia el de la lista.   
    return beneficios