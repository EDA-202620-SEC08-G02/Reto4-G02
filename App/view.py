import sys
import App.logic as logic

from DataStructures.List import array_list as al

default_limit = 1000
sys.setrecursionlimit(default_limit * 10)


def new_logic():
    """
        Se crea una instancia del controlador
    """
    return logic.new_logic()

def print_menu():
    print("Bienvenido")
    print("0- Cargar información")
    print("1- Ejecutar Requerimiento 1")
    print("2- Ejecutar Requerimiento 2")
    print("3- Ejecutar Requerimiento 3")
    print("4- Ejecutar Requerimiento 4")
    print("5- Ejecutar Requerimiento 5")
    print("6- Ejecutar Requerimiento 6")
    print("7- Salir")

def via(e):
    if e["name"]:
        return e["name"]
    return "Vía sin nombre"


def print_node(n):
    semaforo = "Sí" if n["traffic_signal"] else "No"
    print(f"  Id: {n['node_id']} | Lat: {n['latitude']} | Lon: {n['longitude']} | Semáforo: {semaforo}")


def print_edge(e):
    print(f"  Id: {e['edge_id']} | Origen: {e['source']} | Destino: {e['target']} | "
          f"Dist: {e['distance_m']} m | Vel: {e['speed_kph']} km/h | "
          f"Tiempo: {e['travel_time_s']} s | Vía: {e['highway']}")


def print_all(lst, printer):
    for i in range(logic.al.size(lst)):
        printer(logic.al.get_element(lst, i))


def print_list_cut(lst, n, printer):
    total = logic.al.size(lst)
    if total <= 2 * n:
        for i in range(total):
            printer(logic.al.get_element(lst, i))
    else:
        for i in range(n):
            printer(logic.al.get_element(lst, i))
        print("  ...")
        for i in range(total - n, total):
            printer(logic.al.get_element(lst, i))

def load_data(control):
    """
    Carga los datos
    """
    size = input("Tamaño del archivo (05, 25, 50, 75, 100): ").strip()
    st = logic.load_data(control, size)
    print(f"\nTiempo de carga: {st['load_time_ms']:.2f} ms")
    print(f"Nodos cargados: {st['total_nodes']}")
    print(f"Arcos grafo dirigido: {st['directed_edges']}")
    print(f"Arcos grafo no dirigido: {st['undirected_edges']}")
    print(f"Arco con mayor tiempo estimado: {st['max_time_edge']}")
    print(f"Arco con mayor distancia: {st['max_dist_edge']}")
    print(f"Nodos con semáforo: {st['signal_nodes']}")
    print(f"Arcos de un solo sentido: {st['oneway_edges']}")
    print("\nPrimeros 5 nodos:")
    print_all(st["first_nodes"], print_node)
    print("Últimos 5 nodos:")
    print_all(st["last_nodes"], print_node)
    print("\nPrimeros 5 arcos:")
    print_all(st["first_edges"], print_edge)
    print("Últimos 5 arcos:")
    print_all(st["last_edges"], print_edge)
    print()
    return st


def print_data(control, id):
    """
        Función que imprime un dato dado su ID
    """
    #TODO: Realizar la función para imprimir un elemento
    pass

def print_req_1(control):
    """
        Función que imprime la solución del Requerimiento 1 en consola
    """
    origen = int(input("Ingrese el ID del nodo de origen: "))
    destino = int(input("Ingrese el ID del nodo de destino: "))

    resultado = logic.req_1(control, origen, destino)

    print("\n" + "=" * 55)
    print("           RESULTADOS REQUERIMIENTO 1")
    print("=" * 55)
    print("Tiempo de ejecución:", round(resultado["time_ms"], 2), "ms")
    if not resultado["found"]:
        print("No existe una ruta entre los nodos indicados.")
    else:    
        print("Número total de nodos:", resultado["num_nodes"])
        print("Número total de segmentos:", resultado["num_edges"])
        print("Distancia total:", round(resultado["total_distance_m"], 2), "m")
        print("Tiempo estimado de viaje:", round(resultado["total_time_s"], 2), "s")

        print("\nNodos de la ruta:")

        lista_nodos = resultado["nodes"]
        total_nodos = al.size(lista_nodos)
        for i in range(total_nodos):
            if total_nodos <= 10 or i < 5 or i >= total_nodos - 5:
                nodo = al.get_element(lista_nodos, i)
                print("--------------------------------")
                print("ID:", nodo["node_id"])
                print("Latitud:", nodo["latitude"])
                print("Longitud:", nodo["longitude"])
            elif i == 5:
                print("\n...\n")

    print("\nSegmentos de la ruta:")

    lista_arcos = resultado["edges"]
    total_arcos = al.size(lista_arcos)

    for i in range(total_arcos):

        if total_arcos <= 10 or i < 5 or i >= total_arcos - 5:
            arco = al.get_element(lista_arcos, i)

            print("--------------------------------")
            print("ID:", arco["edge_id"])
            print("Nombre de la vía:", arco["name"])
            print("Velocidad estimada:", arco["speed_kph"], "km/h")

        elif i == 5:
            print("\n...\n")


def print_req_2(control):
    """
        Función que imprime la solución del Requerimiento 2 en consola
    """
    origen = int(input("Id nodo origen: "))
    destino = int(input("Id nodo destino: "))
    max_time = float(input("Tiempo máximo permitido (s): "))
    r = logic.req_2(control, origen, destino, max_time)
    print("\n" + "=" * 55)
    print("           RESULTADOS REQUERIMIENTO 2")
    print("=" * 55)
    print(f"\nTiempo de ejecución: {r['time_ms']:.2f} ms")
    if not r["found"]:
        print("No existe una ruta entre los nodos indicados.\n")
    else:
        viable = "Sí" if r["within_time_limit"] else "No"
        print(f"Alcanzable dentro del límite de tiempo: {viable}")
        print(f"Tiempo mínimo total: {r['total_time_s']:.2f} s")
        print(f"Distancia total: {r['total_distance_m']:.2f} m")
        print(f"Nodos: {r['num_nodes']} | Segmentos: {r['num_edges']}")
        print("\nPrimeros 5 nodos de la ruta:")
        print_all(r["first_nodes"], lambda n: print(
            f"  Id: {n['node_id']} | Lat: {n['latitude']} | Lon: {n['longitude']}"))
        print("\nÚltimos 5 nodos de la ruta:")
        print_all(r["last_nodes"], lambda n: print(
            f"  Id: {n['node_id']} | Lat: {n['latitude']} | Lon: {n['longitude']}"))
        print("\nArcos de la ruta:")
        print_list_cut(r["edges"], 10, lambda e: print(
            f"  Id: {e['edge_id']} | Vía: {e['name']} | Tiempo: {e['travel_time_s']} s"))
        print()


def print_req_3(control):
    """
        Función que imprime la solución del Requerimiento 3 en consola
    """
    origen = int(input("Id nodo origen: "))
    destino = int(input("Id nodo destino: "))
    r = logic.req_3(control, origen, destino)
    print("\n" + "=" * 55)
    print("           RESULTADOS REQUERIMIENTO 3")
    print("=" * 55)
    print(f"\nTiempo de ejecución: {r['time_ms']:.2f} ms")
    if not r["found"]:
        print("No existe una ruta entre los nodos indicados.\n")
    else:
        print(f"Distancia total: {r['distance']:.2f} m")
        print(f"Tiempo estimado total: {r['time']:.2f} s")
        print(f"Nodos: {r['num_nodes']} | Segmentos: {r['num_edges']}")
        print("\nNodos de la ruta:")
        print_list_cut(r["nodes"], 5, lambda n: print(
            f"  Id: {n['node_id']} | Lat: {n['latitude']} | Lon: {n['longitude']}"))
        print("\nArcos de la ruta:")
        print_list_cut(r["edges"], 10, lambda e: print(
            f"  Id: {e['edge_id']} | Vía: {via(e)} | Longitud: {e['distance_m']} m"))
        print()


def print_req_4(control):
    """
        Función que imprime la solución del Requerimiento 4 en consola
    """
    origen = int(input("Id nodo inicial: "))
    r = logic.req_4(control, origen)
    print("\n" + "=" * 55)
    print("           RESULTADOS REQUERIMIENTO 4")
    print("=" * 55)
    print(f"\nTiempo de ejecución: {r['time_ms']:.2f} ms")
    if not r["found"]:
        print("El nodo inicial no existe en el grafo.\n")
    else:
        print(f"Nodos alcanzables (incluye el inicial): {r['reachable_count']}")
        print(f"Nodos NO alcanzables: {r['unreachable_count']}")
        print(f"Nodo más lejano en tiempo: {r['farthest_time_id']} ({r['farthest_time']:.2f} s)")
        print(f"Nodo más lejano en distancia: {r['farthest_dist_id']} ({r['farthest_dist']:.2f} m)")
        print("\nNodos alcanzables (ordenados por Id):")
        print_list_cut(r["reachable"], 10, lambda x: print(
            f"  Id: {x['id']} | Ruta tiempo: {x['nodes_time']} nodos, {x['time']:.2f} s"
            f" | Ruta distancia: {x['nodes_dist']} nodos, {x['distance']:.2f} m"))
        print()


def print_req_5(control):
    """
    Función que imprime la solución del Requerimiento 5 en consola
    """
    origen = int(input("Ingrese el ID del nodo origen: "))
    radius_km = float(input("Ingrese el radio de búsqueda en kilómetros: "))

    result = logic.req_5(control, origen, radius_km)

    print(f"\nTiempo de ejecución: {result['time_ms']:.2f} ms")
    if not result or not result.get("found"):
        print(f"No se encontró el nodo origen {origen} o no fue posible procesar la consulta.\n")
    else:
        print("\n" + "=" * 55)
        print("           RESULTADOS REQUERIMIENTO 5")
        print("=" * 55)
        print(f"Total de nodos en la zona circular: {result['total_nodes']}")
        print(f"Total de conexiones/aristas en el MST: {result['total_edges']}")
        print(f"Costo total del MST: {result['total_cost_m']:.2f} metros")
        print(f"Nodos con semáforo en la zona: {result['signal_nodes']}")
        print("-" * 55)
        print("Conexiones del Árbol de Expansión Mínima (MST):")

        print_list_cut(result["edges"], 10, lambda e: print(
            f"  Id: {e['edge_id']} | {e['source']} -> {e['target']} | Vía: {e['name']} | Distancia: {e['distance_m']:.2f} m"))
        
        print("=" * 55 + "\n")


def print_req_6(control):
    """
        Función que imprime la solución del Requerimiento 6 en consola
    """
    origen = int(input("Ingrese el ID del nodo de origen: "))
    destino = int(input("Ingrese el ID del nodo de destino: "))
    resultado = logic.req_6(control, origen, destino)

    print("\n" + "=" * 55)
    print("           RESULTADOS REQUERIMIENTO 6")
    print("=" * 55)
    print("Tiempo de ejecución:", round(resultado["time_ms"], 2), "ms")

    if resultado["found"]:

        ida = resultado["ida"]
        regreso = resultado["regreso"]
        
        print("\n--- RUTA DE IDA ---")
        print("Distancia total:", round(ida["total_distance_m"], 2), "m")
        print("Tiempo total:", round(ida["total_time_s"], 2), "s")
        print("Tiempo en semáforos:", ida["signal_time_s"], "s")
        print("Número de arcos:", ida["num_edges"])

        print("\nSegmentos de la ruta de ida:")
        lista_ida = ida["edges"]

        for i in range(al.size(lista_ida)):
            arco = al.get_element(lista_ida, i)
            print("--------------------------------")
            print("ID:", arco["edge_id"])
            print("Nombre de la vía:", arco["name"])
            print("Tiempo estimado:", arco["travel_time_s"], "s")
            print("Longitud:", arco["distance_m"], "m")

        print("\n--- RUTA DE REGRESO ---")
        print("Distancia total:", round(regreso["total_distance_m"], 2), "m")
        print("Tiempo total:", round(regreso["total_time_s"], 2), "s")
        print("Tiempo en semáforos:", regreso["signal_time_s"], "s")
        print("Número de arcos:", regreso["num_edges"])
        print("\nSegmentos de la ruta de regreso:")

        lista_regreso = regreso["edges"]
        for i in range(al.size(lista_regreso)):
            arco = al.get_element(lista_regreso, i)
            print("--------------------------------")
            print("ID:", arco["edge_id"])
            print("Nombre de la vía:", arco["name"])
            print("Tiempo estimado:", arco["travel_time_s"], "s")
            print("Longitud:", arco["distance_m"], "m")
    else:
        print("No existe una ruta circular entre los nodos indicados.")


# Se crea la lógica asociado a la vista
control = new_logic()

# main del ejercicio
def main():
    """
    Menu principal
    """
    working = True
    #ciclo del menu
    while working:
        print_menu()
        inputs = input('Seleccione una opción para continuar\n')
        if int(inputs) == 0:
            print("Cargando información de los archivos ....\n")
            data = load_data(control)
        elif int(inputs) == 1:
            print_req_1(control)

        elif int(inputs) == 2:
            print_req_2(control)

        elif int(inputs) == 3:
            print_req_3(control)

        elif int(inputs) == 4:
            print_req_4(control)

        elif int(inputs) == 5:
            print_req_5(control)

        elif int(inputs) == 6:
            print_req_6(control)

        elif int(inputs) == 7:
            working = False
            print("\nGracias por utilizar el programa") 
        else:
            print("Opción errónea, vuelva a elegir.\n")
    sys.exit(0)
