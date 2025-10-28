# Datos ejemplo:
#'María': ('08', '16') indica que María entra a las 8 h y sale a las 16 h.


horarios = {
    'María': ('08', '16'),
    'Juan':  ('09', '17'),
    'Ana':   ('07', '15'),
    'Pedro': ('10', '18'),
    'Lucía': ('08', '14'),
    'Carlos':('09', '18')
}

# Mostrar registros
def mostrar_registros():
    """Muestra todos los empleados y sus horarios, numerados."""
    print("\n--- Registros de Empleados ---")
    
    for i, (nombre, (entrada, salida)) in enumerate(horarios.items(), start=1):
        print(f"{i}. {nombre} (Entrada: {entrada}h, Salida: {salida}h)")

# Contar entradas
def contar_entradas():
    """Pregunta una hora y cuenta cuántos entraron antes o a esa hora."""
    print("\n--- Contar Entradas ---")
    
    try:
        hora_limite_str = input("Introduce la hora límite (0-23): ")
        hora_limite = int(hora_limite_str)

        #  validacion rango de hora
        if hora_limite < 0 or hora_limite > 23:
            print(f"Error: La hora '{hora_limite}' está fuera del rango 0-23.")
            return

        contador = 0
        
        for nombre, (entrada, salida) in horarios.items():
            
            if int(entrada) <= hora_limite:
                contador += 1
        
        print(f"\nResultados: {contador} empleado(s) entraron a las {hora_limite}h o antes.")

    except ValueError:
        # El try/except captura si el usuario no introduce un número
        print(f"Error: '{hora_limite_str}' no es un número entero válido.")

# Menú principal
def menu():    
    # Bucle 'while' para que el menú se repita
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Mostrar todos los registros")
        print("2. Contar entradas por hora")
        print("3. Salir")
        opcion = input("Selecciona una opción [1] [2] [3]): ")

        if opcion == '1':
            mostrar_registros()
        elif opcion == '2':
            contar_entradas()
        elif opcion == '3':
            print("Saliendo del programa...")
            break # Rompe el bucley termina
        else:
            print("Opción no válida. Por favor, introduce [1] [2] [3].")

# 4. Punto de entrada
# Esta es la forma estándar en Python de ejecutar código
# solo cuando el script se corre directamente.
if __name__ == '__main__':
    menu()