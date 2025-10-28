contador_entradas = 0
salida_mas_temprana = 24
nombre_salida_temprana = ""

print("Sistema de Horarios")

# número de empleados debe ser positivo
num_empleados = 0
while num_empleados <= 0:

   num_empleados_str = input("¿Cuántos empleados quieres registrar? ")
   num_empleados = int(num_empleados_str)
   if num_empleados <= 0:
      print("El número de empleados tiene que ser mayor que 0.")

# hora de referencia debe estar entre 0 y 23
hora_referencia = -1 
while hora_referencia < 0 or hora_referencia > 23:
   hora_referencia_str = input("Introduce la hora de referencia (0-23): ")
   hora_referencia = int(hora_referencia_str)
   if hora_referencia < 0 or hora_referencia > 23: 
      print("La hora de referencia debe ser un número entre 0 y 23.")

print("\n--- Inicio del registro de empleados ---")

# loop registrar a los empleados
# contador avanza si datos de empleado son correctos
i = 0
while i < num_empleados:
    print(f"\nDatos del empleado {i + 1}/{num_empleados}:")
    
    nombre = input("Nombre del empleado: ")
    hora_entrada_str = input(f"Hora de entrada de {nombre} (0-23): ")
    hora_salida_str = input(f"Hora de salida de {nombre} (0-23): ")

    hora_entrada = int(hora_entrada_str)
    hora_salida = int(hora_salida_str)

    # estén entre 0 y 23
    if hora_entrada < 0 or hora_entrada > 23:
        print(f"Error: la hora de entrada ({hora_entrada}) debe estar entre 0 y 23.")
        print("Vuelve a introducir los datos de este empleado.")
        
    elif hora_salida < 0 or hora_salida > 23:
        print(f"Error: la hora de salida ({hora_salida}) debe estar entre 0 y 23.")
        print("Vuelve a introducir los datos de este empleado.")
        
    #  hora salida posterior a entrada
    elif hora_salida <= hora_entrada:
        print(f"Error: la hora de salida ({hora_salida}) debe ser mayor que la de entrada ({hora_entrada}).")
        print("Vuelve a introducir los datos de este empleado.")
        
    else:
        # Si datos son correctos, procesamos
        print(f"Datos de {nombre} guardados.")
        
        # puntualidad
        if hora_entrada <= hora_referencia:
            contador_entradas = contador_entradas + 1
            
        if hora_salida < salida_mas_temprana:

            salida_mas_temprana = hora_salida
            nombre_salida_temprana = nombre
            
        i = i + 1

# Resultados.
print("--- Resultados Finales ---")
print(f"Hora de referencia establecida: {hora_referencia}:00")
print(f"Total de empleados que entraron a las {hora_referencia}:00 o antes: {contador_entradas}")
print(f"Empleado con la salida más temprana: {nombre_salida_temprana} (Salió a las {salida_mas_temprana}:00)")