import csv

class RegistroHorario:
    def __init__(self, empleado: str, dia: str, entrada: int, salida: int):
        self.empleado = empleado
        self.dia = dia
        self.entrada = entrada
        self.salida = salida

    def duracion(self) -> int:
        #Devuelve la cantidad de horas trabajadas en este registro
        return self.salida - self.entrada

    def __repr__(self):
        # Ayuda a que la depuración sea más fácil
        return f"<Registro: {self.empleado} ({self.dia} {self.entrada}-{self.salida})>"

# --- Función para crear el CSV de ejemplo ---
def crear_csv_ejemplo():
    print("Creando 'horarios.csv' de ejemplo...")
    
    

    datos = [
        ['nombre_empleado', 'dia', 'hora_entrada', 'hora_salida'],
        ['Ana', 'Lunes', 9, 17],
        ['Cassius', 'Lunes', 8, 16],
        ['Mario', 'Martes', 10, 18],
        ['Marvin', 'Miercoles', 7, 15],
        ['Rodrigo', 'Viernes', 9, 18],
        ['Diana', 'Sabado', 10, 19],
        ['Motis', 'Domingo', 12, 16],
        ['Llorens', 'Viernes', 8, 17],   
        ['John Stucom', 'Sabado', 9, 15],
    ]
    
    try:
        with open('horarios.csv', 'w', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f, delimiter=';') 
            escritor.writerows(datos)
    except IOError as e:
        print(f"Error al escribir el CSV de ejemplo: {e}")


def solucion_ejercicios_1_al_5():
    print("\n--- Procesando Ejercicios 1-5 ---")
    
    # 3. Lectura del CSV y creación de estructuras
    registros = []
    empleados_por_dia = {}   
    registros_por_empleado = {} 
    
    try:
        with open('horarios.csv', newline='', encoding='utf-8') as f:
            lector = csv.reader(f, delimiter=';')
            
            next(lector, None) 
            
            for fila in lector:
                nombre, dia, h_entrada, h_salida = fila
                
                registro = RegistroHorario(nombre, dia, int(h_entrada), int(h_salida))
                registros.append(registro)
                
                if dia not in empleados_por_dia:
                    empleados_por_dia[dia] = set()
                empleados_por_dia[dia].add(nombre)
                
                if nombre not in registros_por_empleado:
                    registros_por_empleado[nombre] = []
                registros_por_empleado[nombre].append(registro)

    except FileNotFoundError:
        print("Error: 'horarios.csv' no encontrado.")
        return
    except Exception as e:
        print(f"Error durante la lectura del CSV: {e}")
        return

    print(f"Lectura completa. {len(registros)} registros procesados.")

    #  Ejercicio 1: Empleados madrugadores ---
    hora_referencia = 9
    
    with open('madrugadores.csv', 'w', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f, delimiter=';')
        escritor.writerow(['Empleado', 'Hora_Entrada'])
        
        madrugadores = set() 
        for r in registros:
            if r.entrada < hora_referencia:
                madrugadores.add( (r.empleado, r.entrada) )
        
        for datos_madrugador in sorted(list(madrugadores), key=lambda x: x[1]):
             escritor.writerow(datos_madrugador)

    print("Ejercicio 1: 'madrugadores.csv' generado.")

    # Ejercicio 2: Intersección de días (Lunes Y Viernes) ---
    lunes = empleados_por_dia.get('Lunes', set())
    viernes = empleados_por_dia.get('Viernes', set())
    
    lunes_y_viernes = lunes & viernes
    
    print(f"Ejercicio 2: Empleados que trabajaron Lunes Y Viernes: {lunes_y_viernes}")

    with open('en_dos_dias.csv', 'w', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f, delimiter=';')
        escritor.writerow(['Empleado'])
        for empleado in lunes_y_viernes:
            escritor.writerow([empleado])
            
    print("Ejercicio 2: 'en_dos_dias.csv' generado.")

    # Ejercicio 3: Empleados exclusivos (Sábado PERO NO Domingo) ---
    sabado = empleados_por_dia.get('Sabado', set())
    domingo = empleados_por_dia.get('Domingo', set())
    
    solo_sabado = sabado - domingo
    
    print(f"Ejercicio 3: Empleados que trabajaron Sábado PERO NO Domingo: {solo_sabado}")

    # Ejercicio 4: Resumen semanal (Días y Horas) ---
    with open('resumen_semanal.csv', 'w', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f, delimiter=';')
        escritor.writerow(['Empleado', 'Dias_Trabajados', 'Horas_Totales'])
        
        for empleado, lista_registros in registros_por_empleado.items():
            dias_unicos = {r.dia for r in lista_registros}
            dias_trabajados = len(dias_unicos)
            
            horas_totales = sum(r.duracion() for r in lista_registros)
            
            escritor.writerow([empleado, dias_trabajados, horas_totales])
            
    print("Ejercicio 4: 'resumen_semanal.csv' generado.")

    # Ejercicio 5: Filtrado por duración (>= 6h en TODAS sus jornadas) ---
    
    # Set de todos los empleados
    todos_empleados = set(registros_por_empleado.keys())
    
    # Set de empleados que tuvieron AL MENOS UN turno corto (< 6h)
    empleados_turno_corto = {r.empleado for r in registros if r.duracion() < 6}
    
    # La solución son todos menos los que tuvieron algún turno corto
    empleados_cumplidores = todos_empleados - empleados_turno_corto
    
    print(f"Ejercicio 5: Empleados con TODOS sus turnos >= 6h: {empleados_cumplidores}")


# Ejercicio 6 (Refactor con Clases) ---

class Empleado:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.registros = []

    def agregar_registro(self, registro: RegistroHorario):
        self.registros.append(registro)

    def horas_totales(self) -> int:
        return sum(r.duracion() for r in self.registros)

    def dias_trabajados(self) -> int:
        # días únicos usando un set
        return len({r.dia for r in self.registros})

    def fila_csv(self) -> list:
        return [self.nombre, self.dias_trabajados(), self.horas_totales()]

class GestorHorarios:
    def __init__(self, fichero_entrada: str):
        self.fichero_entrada = fichero_entrada
        # Diccionario que almacena {nombre: Objeto Empleado}
        self.empleados = {} 

    def leer_registros(self):
        print(f"Gestor: Leyendo '{self.fichero_entrada}'...")
        try:
            with open(self.fichero_entrada, newline='', encoding='utf-8') as f:
                lector = csv.reader(f, delimiter=';')
                next(lector, None) 
                
                for fila in lector:
                    nombre, dia, h_entrada, h_salida = fila
                    registro = RegistroHorario(nombre, dia, int(h_entrada), int(h_salida))
                    
                    if nombre not in self.empleados:
                        self.empleados[nombre] = Empleado(nombre)
                    
                    self.empleados[nombre].agregar_registro(registro)
                    
            print(f"Gestor: Lectura completa. {len(self.empleados)} empleados cargados.")
            
        except FileNotFoundError:
            print(f"Gestor Error: No se encontró el archivo '{self.fichero_entrada}'")
        except Exception as e:
            print(f"Gestor Error: {e}")

    def escribir_resumen(self, fichero_salida: str):
        if not self.empleados:
            print("Gestor: No hay datos de empleados para escribir.")
            return

        try:
            with open(fichero_salida, 'w', newline='', encoding='utf-8') as f:
                escritor = csv.writer(f, delimiter=';')
                escritor.writerow(['Empleado', 'Dias_Trabajados', 'Horas_Totales'])
                
                for empleado_obj in self.empleados.values():

                    escritor.writerow(empleado_obj.fila_csv())
            
            print(f"Gestor: Resumen generado en '{fichero_salida}'.")
            
        except IOError as e:
            print(f"Gestor Error: No se pudo escribir '{fichero_salida}': {e}")


def solucion_ejercicio_6_clases():
    print("\n--- Procesando Ejercicio 6 (Clases) ---")
    
    gestor = GestorHorarios('horarios.csv')
    gestor.leer_registros()
    gestor.escribir_resumen('resumen_clases.csv')


# Ejecución
if __name__ == "__main__":
    
    crear_csv_ejemplo()
    
    solucion_ejercicios_1_al_5()
    
    solucion_ejercicio_6_clases()