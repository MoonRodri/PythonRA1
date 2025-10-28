import csv
import os
from datetime import datetime, date

# --- DEFINICIÓN DE CLASES ---
# ----------------------------------------------------


class Cliente:
    def __init__(self, id_cliente, nombre, email, fecha_registro):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.email = email
        # Convertimos el string de fecha (YYYY-MM-DD) a un objeto date
        self.fecha_registro = datetime.strptime(fecha_registro, '%Y-%m-%d').date()

    def antiguedad_dias(self):
        hoy = date.today()
        diferencia = hoy - self.fecha_registro
        return diferencia.days

    def __str__(self):
        return f"[Cliente ID: {self.id_cliente}] {self.nombre} ({self.email}) - Antigüedad: {self.antiguedad_dias()} días"


class Evento:
    def __init__(self, id_evento, nombre, fecha, capacidad, precio, categoria):
        self.id_evento = id_evento
        self.nombre = nombre
        self.fecha = datetime.strptime(fecha, '%Y-%m-%d').date()
        self.capacidad = int(capacidad)
        self.precio = float(precio)
        self.categoria = categoria

    def dias_hasta_evento(self):
        hoy = date.today()
        diferencia = self.fecha - hoy
        # Si la diferencia es negativa (el evento ya pasó), devolvemos 0
        return max(0, diferencia.days)

    def __str__(self):
        dias = self.dias_hasta_evento()
        estado = f"(Faltan {dias} días)" if dias > 0 else "(Finalizado)"
        return f"[Evento ID: {self.id_evento}] {self.nombre} [{self.categoria}] - Fecha: {self.fecha} {estado} | Precio: ${self.precio:.2f}"


class Venta:
    def __init__(self, id_venta, id_cliente, id_evento, fecha_venta, cantidad):
        self.id_venta = id_venta
        self.id_cliente = id_cliente
        self.id_evento = id_evento
        self.fecha_venta = datetime.strptime(fecha_venta, '%Y-%m-%d').date()
        self.cantidad = int(cantidad)

    def __str__(self):
        try:
            nombre_cliente = clientes[self.id_cliente].nombre
            nombre_evento = eventos[self.id_evento].nombre
        except KeyError:
            nombre_cliente = "Cliente ID Desconocido"
            nombre_evento = "Evento ID Desconocido"
            
        return f"[Venta ID: {self.id_venta}] Fecha: {self.fecha_venta} | Cliente: {nombre_cliente} | Evento: {nombre_evento} | Cantidad: {self.cantidad}"

# --- VARIABLES GLOBALES Y CONSTANTES ---
# ----------------------------------------------------

clientes = {} 
eventos = {}
ventas = []

RUTA_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')

# --- FUNCIONALIDAD: GESTIÓN DE DATOS ---
# ----------------------------------------------------
def cargar_datos():
    print("Cargando datos desde CSV...")
    global clientes, eventos, ventas
    
    # Mostrar y comprobar la carpeta de datos (usa la carpeta 'data' dentro de la carpeta del script)
    print(f"Usando carpeta de datos: {RUTA_DATA}")
    if not os.path.isdir(RUTA_DATA):
        print(f"Error: la carpeta de datos no existe en: {RUTA_DATA}")
        print("Asegúrate de que 'data' está dentro de la carpeta que contiene este script.")
        return
    
    # Reiniciamos las colecciones para evitar duplicados si se llama varias veces
    clientes = {}
    eventos = {}
    ventas = []

    try:
        # Cargar Clientes
        ruta_clientes = os.path.join(RUTA_DATA, 'clientes.csv')
        with open(ruta_clientes, mode='r', encoding='utf-8') as f:
            lector = csv.DictReader(f)
            for fila in lector:
                cliente = Cliente(**fila) # Usamos desempaquetado de diccionario
                clientes[cliente.id_cliente] = cliente

        # Cargar Eventos
        ruta_eventos = os.path.join(RUTA_DATA, 'eventos.csv')
        with open(ruta_eventos, mode='r', encoding='utf-8') as f:
            lector = csv.DictReader(f)
            for fila in lector:
                evento = Evento(**fila)
                eventos[evento.id_evento] = evento

        # Cargar Ventas
        ruta_ventas = os.path.join(RUTA_DATA, 'ventas.csv')
        with open(ruta_ventas, mode='r', encoding='utf-8') as f:
            lector = csv.DictReader(f)
            for fila in lector:
                venta = Venta(**fila)
                ventas.append(venta)

        print(f"Datos cargados: {len(clientes)} clientes, {len(eventos)} eventos, {len(ventas)} ventas.")

    except FileNotFoundError as e:
        print(f"Error: No se encontró el archivo '{e.filename}'.")
        print("Asegúrate de que la carpeta 'data' existe y contiene los CSV.")
    except Exception as e:
        print(f"Error inesperado al cargar datos: {e}")

def listar(tabla):
    if tabla == "clientes":
        if not clientes:
            print("No hay clientes cargados.")
            return
        
        print("\n--- Listado de Clientes ---")
        for cliente in clientes.values(): # Iteramos sobre los valores del diccionario
            print(cliente)
            
    elif tabla == "eventos":
        if not eventos:
            print("No hay eventos cargados.")
            return
        
        print("\n--- Listado de Eventos ---")
        for evento in eventos.values():
            print(evento)
            
    elif tabla == "ventas":
        if not ventas:
            print("No hay ventas cargadas.")
            return
        
        print("\n--- Listado de Ventas ---")
        for venta in ventas:
            print(venta)
    else:
        print("Error: Tabla desconocida.")

# --- FUNCIONALIDAD: ALTA CLIENTE ---
# ----------------------------------------------------

def validar_fecha_simple(fecha_str):
    try:
        datetime.strptime(fecha_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validar_email_simple(email):
    return '@' in email and '.' in email

def alta_cliente():
    print("\n--- Alta de Nuevo Cliente ---")
    
    # Generamos un nuevo ID automáticamente para evitar colisiones
    # Asumimos IDs tipo 'C001', 'C002', etc.
    if clientes:
        ids_numericos = [int(id_cli[1:]) for id_cli in clientes.keys() if id_cli.startswith('C') and id_cli[1:].isdigit()]
        nuevo_id_num = max(ids_numericos) + 1 if ids_numericos else 1
    else:
        nuevo_id_num = 1
    
    nuevo_id = f"C{nuevo_id_num:03d}" # Formato C001, C002...

    nombre = input("Nombre: ")
    
    email = ""
    while not validar_email_simple(email):
        email = input("Email (debe contener '@' y '.'): ")
        if not validar_email_simple(email):
            print("Email inválido.")

    fecha_registro = ""
    while not validar_fecha_simple(fecha_registro):
        fecha_registro = input(f"Fecha registro (YYYY-MM-DD) [default: hoy {date.today()}]: ")
        if not fecha_registro: # Si el usuario da Enter
            fecha_registro = date.today().strftime('%Y-%m-%d')
            break
        if not validar_fecha_simple(fecha_registro):
            print("Formato de fecha inválido.")

    try:
        # 1. Crear el objeto y añadirlo a la colección en memoria
        nuevo_cliente = Cliente(nuevo_id, nombre, email, fecha_registro)
        clientes[nuevo_id] = nuevo_cliente

        # 2. Guardado incremental en el CSV
        ruta_clientes = os.path.join(RUTA_DATA, 'clientes.csv')
        
        # 'a' (append) para añadir al final. newline=''  importante para CSV
        with open(ruta_clientes, mode='a', encoding='utf-8', newline='') as f:
            cabeceras = ['id_cliente', 'nombre', 'email', 'fecha_registro']
            writer = csv.DictWriter(f, fieldnames=cabeceras)
            
            # Escribimos la fila nueva
            writer.writerow({
                'id_cliente': nuevo_id,
                'nombre': nombre,
                'email': email,
                'fecha_registro': fecha_registro
            })

        print(f"Cliente '{nombre}' (ID: {nuevo_id}) añadido y guardado en CSV.")

    except Exception as e:
        print(f"Error al guardar el nuevo cliente: {e}")

# --- FUNCIONALIDAD: FILTROS Y ESTADÍSTICAS  ---
# ----------------------------------------------------

def filtrar_ventas_por_rango():
    print("\n--- Filtrar Ventas por Rango de Fechas ---")
    if not ventas:
        print("No hay ventas cargadas para filtrar.")
        return

    fecha_inicio_str = input("Fecha de inicio (YYYY-MM-DD): ")
    fecha_fin_str = input("Fecha de fin (YYYY-MM-DD): ")

    if not validar_fecha_simple(fecha_inicio_str) or not validar_fecha_simple(fecha_fin_str):
        print("Error: Formato de fecha inválido. Use YYYY-MM-DD.")
        return

    try:
        fecha_inicio = datetime.strptime(fecha_inicio_str, '%Y-%m-%d').date()
        fecha_fin = datetime.strptime(fecha_fin_str, '%Y-%m-%d').date()

        if fecha_inicio > fecha_fin:
            print("Error: La fecha de inicio no puede ser posterior a la fecha de fin.")
            return

        print(f"\n--- Ventas entre {fecha_inicio} y {fecha_fin} ---")
        ventas_encontradas = 0
        for venta in ventas:
            if fecha_inicio <= venta.fecha_venta <= fecha_fin:
                print(venta)
                ventas_encontradas += 1
        
        if ventas_encontradas == 0:
            print("No se encontraron ventas en ese rango.")

    except Exception as e:
        print(f"Error procesando las fechas: {e}")

def estadisticas():
    print("\n--- Métricas y Estadísticas ---")
    if not ventas or not eventos:
        print("Se necesitan datos de ventas y eventos cargados.")
        return

    # 1. Ingresos totales y 2. Ingresos por evento (dict)
    ingresos_totales = 0.0
    ingresos_por_evento = {} # Usamos un dict para agrupar

    for venta in ventas:
        try:
            # Necesitamos el precio del evento de esta venta
            evento_venta = eventos[venta.id_evento]
            ingreso_venta = evento_venta.precio * venta.cantidad
            
            ingresos_totales += ingreso_venta
            
            # Agrupamos por nombre de evento
            nombre_evento = evento_venta.nombre
            if nombre_evento in ingresos_por_evento:
                ingresos_por_evento[nombre_evento] += ingreso_venta
            else:
                ingresos_por_evento[nombre_evento] = ingreso_venta
                
        except KeyError:
            # Si una venta apunta a un evento que no existe, la ignoramos
            print(f"Advertencia: Venta {venta.id_venta} apunta a evento {venta.id_evento} no existente.")

    print(f"[1] Ingresos Totales: ${ingresos_totales:.2f}")
    
    print("[2] Ingresos por Evento:")
    for nombre, total in ingresos_por_evento.items():
        print(f"    - {nombre}: ${total:.2f}")

    # 3. Set de categorías existentes
    categorias = {e.categoria for e in eventos.values()}
    print(f"[3] Categorías existentes: {categorias}")

    # 4. Días hasta el evento más próximo
    hoy = date.today()
    eventos_futuros = [e for e in eventos.values() if e.fecha >= hoy]
    
    if eventos_futuros:
        # Buscamos el evento futuro con la fecha mínima
        evento_proximo = min(eventos_futuros, key=lambda ev: ev.fecha)
        print(f"[4] Evento más próximo: {evento_proximo.nombre} (Faltan {evento_proximo.dias_hasta_evento()} días)")
    else:
        print("[4] No hay eventos futuros programados.")

    # 5. Tupla (min, max, media) de precios de eventos
    if eventos:
        precios = [e.precio for e in eventos.values()]
        min_precio = min(precios)
        max_precio = max(precios)
        media_precio = sum(precios) / len(precios)
        resumen_precios = (min_precio, max_precio, media_precio) # Tupla
        print(f"[5] Resumen Precios (Min, Max, Media): ${resumen_precios[0]:.2f}, ${resumen_precios[1]:.2f}, ${resumen_precios[2]:.2f}")
    else:
        print("[5] No hay eventos para analizar precios.")

# --- MENÚ ---
# ----------------------------------------------------

def mostrar_menu():
    print("\n--- Mini-CRM de Eventos ---")
    print("1. Cargar CSV ")
    print("2. Listar Clientes")
    print("3. Listar Eventos")
    print("4. Listar Ventas")
    print("5. Dar de alta nuevo Cliente")
    print("6. Filtrar ventas por rango de fechas")
    print("7. Ver Estadísticas")
    print("0. Salir")
    return input("Seleccione una opción: ")

def main():
    cargar_datos()

    while True:
        opcion = mostrar_menu()

        if opcion == '1':
            cargar_datos()
        elif opcion == '2':
            listar("clientes")
        elif opcion == '3':
            listar("eventos")
        elif opcion == '4':
            listar("ventas")
        elif opcion == '5':
            alta_cliente()
        elif opcion == '6':
            filtrar_ventas_por_rango()
        elif opcion == '7':
            estadisticas()
        elif opcion == '0':
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Inténtelo de nuevo.")

# Punto de entrada estándar de Python
if __name__ == "__main__":
    main()