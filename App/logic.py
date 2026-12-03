from asyncio import graph
import time
import csv
import os
import math
from tracemalloc import start
from DataStructures.Graph import digraph as G
from DataStructures.Map import map_linear_probing as mp
from DataStructures.List import array_list as al
from DataStructures.Priority_queue import priority_queue as pq
from DataStructures.Graph import bfs as bfs
from DataStructures.Stack import stack as st
from DataStructures.Graph import dijkstra as dj

csv.field_size_limit(2147483647)
data_dir = os.path.dirname(os.path.realpath('__file__')) + '/Data/'

def new_logic():
    """
    Crea el catalogo para almacenar las estructuras de datos
    """
    catalog = {
        "directed": G.new_graph(100000),
        "undirected": G.new_graph(100000),
        "nodes": mp.new_map(100000, 0.5),
        "edges": mp.new_map(200000, 0.5),
        "undirected_edges": mp.new_map(300000, 0.5),
        "nodes_list": al.new_list(),
        "edges_list": al.new_list(),
        "stats": None
    }
    return catalog

def to_bool(value):
    return str(value).strip().lower() == "true"


def edge_key(u, v):
    return str(u) + "-" + str(v)


def cmp_node_id(a, b):
    return a["node_id"] < b["node_id"]


def cmp_edge_id(a, b):
    return a["edge_id"] < b["edge_id"]


def sort_list(lst, cmp):
    result = al.merge_sort(lst, cmp)
    if result is None:
        result = lst
    return result


def first_last(lst, n, first):
    result = al.new_list()
    total = al.size(lst)
    if first:
        start, end = 0, min(n, total)
    else:
        start, end = max(0, total - n), total
    for i in range(start, end):
        al.add_last(result, al.get_element(lst, i))
    return result



# Funciones para la carga de datos

def load_data(catalog, filename):
    """
    Carga los datos del reto
    """
    start = get_time()

    filename = str(filename).strip()
    n_nodes, n_signals = load_nodes(catalog, "nodes-" + filename + ".csv")
    st = load_edges(catalog, "edges-" + filename + ".csv")

    catalog["nodes_list"] = sort_list(catalog["nodes_list"], cmp_node_id)
    catalog["edges_list"] = sort_list(catalog["edges_list"], cmp_edge_id)

    end = get_time()
    stats = {
        "load_time_ms": delta_time(start, end),
        "total_nodes": n_nodes,
        "directed_edges": st["directed"],
        "undirected_edges": st["undirected"],
        "max_time_edge": st["max_time_id"],
        "max_dist_edge": st["max_dist_id"],
        "signal_nodes": n_signals,
        "oneway_edges": st["oneway"],
        "first_nodes": first_last(catalog["nodes_list"], 5, True),
        "last_nodes": first_last(catalog["nodes_list"], 5, False),
        "first_edges": first_last(catalog["edges_list"], 5, True),
        "last_edges": first_last(catalog["edges_list"], 5, False),
    }
    catalog["stats"] = stats
    return stats

def load_nodes(catalog, filename):
    n_nodes = 0
    n_signals = 0
    with open(data_dir + filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            node = {
                "node_id": int(row["node_id"]),
                "latitude": float(row["latitude"]),
                "longitude": float(row["longitude"]),
                "traffic_signal": to_bool(row["traffic_signal"]),
            }
            nid = node["node_id"]
            G.insert_vertex(catalog["directed"], nid, node)
            G.insert_vertex(catalog["undirected"], nid, node)
            mp.put(catalog["nodes"], nid, node)
            al.add_last(catalog["nodes_list"], node)
            n_nodes += 1
            if node["traffic_signal"]:
                n_signals += 1
    return n_nodes, n_signals


def load_edges(catalog, filename):
    st = {"directed": 0, "undirected": 0, "oneway": 0,
          "max_time": -1.0, "max_time_id": None,
          "max_dist": -1.0, "max_dist_id": None}

    with open(data_dir + filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            edge = {
                "edge_id": int(row["edge_id"]),
                "source": int(row["source"]),
                "target": int(row["target"]),
                "distance_m": float(row["distance_m"]),
                "speed_kph": float(row["speed_kph"]),
                "travel_time_s": float(row["travel_time_s"]),
                "highway": row["highway"],
                "oneway": to_bool(row["oneway"]),
                "name": row["name"].strip() if row["name"] else "",
            }
            u, v, w = edge["source"], edge["target"], edge["distance_m"]

            G.add_edge(catalog["directed"], u, v, w)
            G.add_edge(catalog["undirected"], u, v, w)
            mp.put(catalog["edges"], edge_key(u, v), edge)
            mp.put(catalog["undirected_edges"], edge_key(u, v), edge)
            al.add_last(catalog["edges_list"], edge)
            st["directed"] += 1
            st["undirected"] += 1

            if edge["oneway"]:
                st["oneway"] += 1
                G.add_edge(catalog["undirected"], v, u, w)
                mp.put(catalog["undirected_edges"], edge_key(v, u), edge)
                st["undirected"] += 1

            t, d, eid = edge["travel_time_s"], edge["distance_m"], edge["edge_id"]
            if t > st["max_time"] or (t == st["max_time"] and eid < st["max_time_id"]):
                st["max_time"], st["max_time_id"] = t, eid
            if d > st["max_dist"] or (d == st["max_dist"] and eid > st["max_dist_id"]):
                st["max_dist"], st["max_dist_id"] = d, eid
    return st

# Funciones de consulta sobre el catálogo


def req_1(catalog, origen, destino):
    """
    Retorna el resultado del requerimiento 1
    """
    inicio = get_time()
    grafo = catalog["directed"]
    nodos = al.new_list()
    aristas = al.new_list()
    dist_total = 0.0
    tiempo_total = 0.0

    if G.contains_vertex(grafo, origen) and G.contains_vertex(grafo, destino):

        busqueda = bfs.bfs(grafo, origen)
        if bfs.has_path_to(destino, busqueda):

            camino = bfs.path_to(destino, busqueda)
            anterior = None
            while not st.is_empty(camino):
                actual = st.pop(camino)
                nodo = mp.get(catalog["nodes"], actual)

                al.add_last(nodos, {
                                     "node_id": nodo["node_id"],
                                     "latitude": nodo["latitude"],
                                     "longitude": nodo["longitude"]
                                   })

                if anterior is not None:

                    arista = mp.get(
                        catalog["edges"],
                        edge_key(anterior, actual)
                    )

                    dist_total += arista["distance_m"]
                    tiempo_total += arista["travel_time_s"]

                    al.add_last(aristas, {
                        "edge_id": arista["edge_id"],
                        "name": road_name(arista),
                        "speed_kph": arista["speed_kph"]
                    })

                anterior = actual

    num_nodos = al.size(nodos)
    num_aristas = al.size(aristas)

    if num_nodos > 10:
        nodos_inicio = first_last(nodos, 5, True)
        nodos_fin = first_last(nodos, 5, False)
        nodos = nodos_inicio
        for i in range(al.size(nodos_fin)):
            al.add_last(nodos, al.get_element(nodos_fin, i))

    if num_aristas > 10:
        aristas_inicio = first_last(aristas, 5, True)
        aristas_fin = first_last(aristas, 5, False)
        aristas = aristas_inicio
        for i in range(al.size(aristas_fin)):
            al.add_last(aristas, al.get_element(aristas_fin, i))

    tiempo_ejec = delta_time(inicio, get_time())

    result = {
        "time_ms": tiempo_ejec,
        "num_nodes": num_nodos,
        "num_edges": num_aristas,
        "total_distance_m": dist_total,
        "total_time_s": tiempo_total,
        "nodes": nodos,
        "edges": aristas
    }

    return result

def road_name(edge):
    name = edge.get("name", "")
    return name if name else "Vía sin nombre"

def req_2(catalog, origen, destino, max_time):
    start = get_time()
    graph = catalog["directed"]
    result = {
        "found": False,
        "within_time_limit": False,
    }

    if G.contains_vertex(graph, origen) and G.contains_vertex(graph, destino):
        info = dijkstra(catalog, origen, "travel_time_s")
        dest_info = mp.get(info, destino)

        if dest_info is not None:
            edges = path_edges(info, origen, destino)
            nodes = al.new_list()
            al.add_last(nodes, mp.get(catalog["nodes"], origen))

            total_distance = 0.0
            edges_report = al.new_list()

            for i in range(al.size(edges)):
                e = al.get_element(edges, i)
                total_distance += e["distance_m"]
                al.add_last(nodes, mp.get(catalog["nodes"], e["target"]))
                al.add_last(edges_report, {
                    "edge_id": e["edge_id"],
                    "name": road_name(e),
                    "travel_time_s": e["travel_time_s"],
                })

            nodes_report = al.new_list()
            for i in range(al.size(nodes)):
                n_data = al.get_element(nodes, i)
                al.add_last(nodes_report, {
                    "node_id": n_data["node_id"],
                    "latitude": n_data["latitude"],
                    "longitude": n_data["longitude"],
                })

            total_time = dest_info["dist"]
            within_limit = total_time <= max_time

            if al.size(edges_report) > 20:
                first_10 = first_last(edges_report, 10, True)
                last_10 = first_last(edges_report, 10, False)
                edges_out = al.new_list()
                for i in range(al.size(first_10)):
                    al.add_last(edges_out, al.get_element(first_10, i))
                for i in range(al.size(last_10)):
                    al.add_last(edges_out, al.get_element(last_10, i))
            else:
                edges_out = edges_report

            result = {
                "found": True,
                "within_time_limit": within_limit,
                "total_time_s": total_time,
                "total_distance_m": total_distance,
                "num_nodes": al.size(nodes),
                "num_edges": al.size(edges),
                "first_nodes": first_last(nodes_report, 5, True),
                "last_nodes": first_last(nodes_report, 5, False),
                "edges": edges_out,
            }

    result["time_ms"] = delta_time(start, get_time())
    return result

def dijkstra(catalog, source, criterio):
    graph = catalog["directed"]
    info = mp.new_map(G.order(graph), 0.5)
    mp.put(info, source, {"dist": 0.0, "edge": None, "hops": 0, "done": False})
    heap = pq.new_heap(True)
    pq.insert(heap, 0.0, source)

    while not pq.is_empty(heap):
        u = pq.remove(heap)
        iu = mp.get(info, u)
        if not iu["done"]:
            iu["done"] = True
            adj = G.adjacents(graph, u)
            for i in range(al.size(adj)):
                v = al.get_element(adj, i)
                e = mp.get(catalog["edges"], edge_key(u, v))
                nd = iu["dist"] + e[criterio]
                iv = mp.get(info, v)
                if iv is None:
                    mp.put(info, v, {"dist": nd, "edge": e, "hops": iu["hops"] + 1, "done": False})
                    pq.insert(heap, nd, v)
                elif (not iv["done"]) and nd < iv["dist"]:
                    iv["dist"] = nd
                    iv["edge"] = e
                    iv["hops"] = iu["hops"] + 1
                    pq.insert(heap, nd, v)
    return info


def path_edges(info, origen, destino):
    rev = al.new_list()
    cur = destino
    while cur != origen:
        e = mp.get(info, cur)["edge"]
        al.add_last(rev, e)
        cur = e["source"]
    path = al.new_list()
    for i in range(al.size(rev) - 1, -1, -1):
        al.add_last(path, al.get_element(rev, i))
    return path

def req_3(catalog, origen, destino):
    start = get_time()
    graph = catalog["directed"]
    result = {"found": False}

    if G.contains_vertex(graph, origen) and G.contains_vertex(graph, destino):
        info = dijkstra(catalog, origen, "distance_m")
        if mp.contains(info, destino):
            edges = path_edges(info, origen, destino)
            nodes = al.new_list()
            al.add_last(nodes, mp.get(catalog["nodes"], origen))
            total_time = 0.0
            for i in range(al.size(edges)):
                e = al.get_element(edges, i)
                total_time += e["travel_time_s"]
                al.add_last(nodes, mp.get(catalog["nodes"], e["target"]))
            result = {
                "found": True,
                "distance": mp.get(info, destino)["dist"],
                "time": total_time,
                "num_nodes": al.size(nodes),
                "num_edges": al.size(edges),
                "nodes": nodes,
                "edges": edges,
            }
    result["time_ms"] = delta_time(start, get_time())
    return result


def req_4(catalog, origen):
    start = get_time()
    graph = catalog["directed"]
    result = {"found": False}

    if G.contains_vertex(graph, origen):
        t_info = dijkstra(catalog, origen, "travel_time_s")
        d_info = dijkstra(catalog, origen, "distance_m")

        reachable = al.new_list()
        far_t, far_t_id = -1.0, None
        far_d, far_d_id = -1.0, None
        nodes_list = catalog["nodes_list"]

        for i in range(al.size(nodes_list)):
            nid = al.get_element(nodes_list, i)["node_id"]
            ti = mp.get(t_info, nid)
            if ti is not None:
                di = mp.get(d_info, nid)
                al.add_last(reachable, {
                    "id": nid,
                    "nodes_time": ti["hops"] + 1,
                    "time": ti["dist"],
                    "nodes_dist": di["hops"] + 1,
                    "distance": di["dist"],
                })
                if ti["dist"] > far_t:
                    far_t, far_t_id = ti["dist"], nid
                if di["dist"] > far_d:
                    far_d, far_d_id = di["dist"], nid

        total = G.order(graph)
        result = {
            "found": True,
            "reachable_count": al.size(reachable),
            "unreachable_count": total - al.size(reachable),
            "farthest_time_id": far_t_id,
            "farthest_time": far_t,
            "farthest_dist_id": far_d_id,
            "farthest_dist": far_d,
            "reachable": reachable,
        }
    result["time_ms"] = delta_time(start, get_time())
    return result

def haversine_km(lat1, lon1, lat2, lon2):
    earth_radius_km = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    r_lat1 = math.radians(lat1)
    r_lat2 = math.radians(lat2)

    a = (math.sin(dlat / 2) ** 2) + (
        math.cos(r_lat1) * math.cos(r_lat2) * (math.sin(dlon / 2) ** 2)
    )
    c = 2 * math.asin(math.sqrt(a))
    return earth_radius_km * c


def cmp_mst_edge(e1, e2):
    a_min, a_max = min(e1["source"], e1["target"]), max(e1["source"], e1["target"])
    b_min, b_max = min(e2["source"], e2["target"]), max(e2["source"], e2["target"])
    if a_min != b_min:
        return a_min < b_min
    return a_max < b_max


def get_undirected_edge(catalog, u, v):
    e = mp.get(catalog["undirected_edges"], edge_key(u, v))
    if e is None:
        e = mp.get(catalog["undirected_edges"], edge_key(v, u))
    if e is None:
        e = mp.get(catalog["edges"], edge_key(u, v))
    if e is None:
        e = mp.get(catalog["edges"], edge_key(v, u))
    return e

def req_5(catalog, origen, radius_km):
    start = get_time()
    graph = catalog["undirected"]
    result = {"found": False}

    if G.contains_vertex(graph, origen):
        origin_node = mp.get(catalog["nodes"], origen)
        lat0, lon0 = origin_node["latitude"], origin_node["longitude"]

        visited = mp.new_map(G.order(graph), 0.5)
        zone_set = mp.new_map(G.order(graph), 0.5)
        queue = al.new_list()

        mp.put(visited, origen, True)
        al.add_last(queue, origen)
        head = 0

        while head < al.size(queue):
            u = al.get_element(queue, head)
            head += 1
            u_data = mp.get(catalog["nodes"], u)
            dist_km = haversine_km(lat0, lon0, u_data["latitude"], u_data["longitude"])

            if dist_km <= radius_km:
                mp.put(zone_set, u, u_data)
                adj = G.adjacents(graph, u)
                for i in range(al.size(adj)):
                    v = al.get_element(adj, i)
                    if mp.get(visited, v) is None:
                        mp.put(visited, v, True)
                        al.add_last(queue, v)

        in_mst = mp.new_map(G.order(graph), 0.5)
        min_heap = pq.new_heap(True)
        mp.put(in_mst, origen, True)

        adj_origen = G.adjacents(graph, origen)
        for i in range(al.size(adj_origen)):
            v = al.get_element(adj_origen, i)
            if mp.get(zone_set, v) is not None:
                e = get_undirected_edge(catalog, origen, v)
                if e is not None:
                    pq.insert(min_heap, e["distance_m"], (origen, v, e))

        mst_edges = al.new_list()
        total_cost = 0.0

        while not pq.is_empty(min_heap):
            item = pq.remove(min_heap)
            if isinstance(item, dict) and "value" in item:
                item = item["value"]
                
            if item is not None:
                u, v, e = item
                if mp.get(in_mst, v) is None:
                    mp.put(in_mst, v, True)
                    total_cost += e["distance_m"]
                    al.add_last(mst_edges, {
                        "edge_id": e["edge_id"],
                        "source": u,
                        "target": v,
                        "name": road_name(e),
                        "distance_m": e["distance_m"],
                    })

                    adj_v = G.adjacents(graph, v)
                    for i in range(al.size(adj_v)):
                        w = al.get_element(adj_v, i)
                        if mp.get(zone_set, w) is not None and mp.get(in_mst, w) is None:
                            ew = get_undirected_edge(catalog, v, w)
                            if ew is not None:
                                pq.insert(min_heap, ew["distance_m"], (v, w, ew))

        zone_keys = mp.key_set(zone_set)
        signal_count = 0
        for i in range(al.size(zone_keys)):
            nid = al.get_element(zone_keys, i)
            ndata = mp.get(zone_set, nid)
            if ndata["traffic_signal"]:
                signal_count += 1

        sorted_edges = sort_list(mst_edges, cmp_mst_edge)
        if al.size(sorted_edges) > 20:
            first_10 = first_last(sorted_edges, 10, True)
            last_10 = first_last(sorted_edges, 10, False)
            edges_out = al.new_list()
            for i in range(al.size(first_10)):
                al.add_last(edges_out, al.get_element(first_10, i))
            for i in range(al.size(last_10)):
                al.add_last(edges_out, al.get_element(last_10, i))
        else:
            edges_out = sorted_edges

        result = {
            "found": True,
            "total_nodes": al.size(zone_keys),
            "total_edges": al.size(sorted_edges),
            "total_cost_m": total_cost,
            "signal_nodes": signal_count,
            "edges": edges_out,
        }

    result["time_ms"] = delta_time(start, get_time())
    return result

def graph_time_signals(catalog, origen, destino):
    grafo = G.new_graph(G.order(catalog["directed"]))
    nodos = catalog["nodes_list"]
    aristas = catalog["edges_list"]
    for i in range(al.size(nodos)):
        node = al.get_element(nodos, i)
        G.insert_vertex(grafo, node["node_id"], node)

    for i in range(al.size(aristas)):
        arista = al.get_element(aristas, i)
        u = arista["source"]
        v = arista["target"]
        peso = arista["travel_time_s"]
        nodo = mp.get(catalog["nodes"], v)
        if v != origen and v != destino:
            if nodo["traffic_signal"]:
                peso += 30
        G.add_edge(grafo, u, v, peso)

    return grafo


def process_route(catalog, path, origen, destino):
    aristas = al.new_list()
    dist_total = 0.0
    tiempo_total = 0.0
    tiempo_signal = 0
    anterior = None

    while not st.is_empty(path):
        actual = st.pop(path)
        nodo = mp.get(catalog["nodes"], actual)

        if actual != origen and actual != destino:
            if nodo["traffic_signal"]:
                tiempo_signal += 30

        if anterior is not None:
            arista = mp.get(catalog["edges"],edge_key(anterior, actual))
            dist_total += arista["distance_m"]
            tiempo_total += arista["travel_time_s"]

            al.add_last(aristas, {"edge_id": arista["edge_id"],
                                  "name": road_name(arista),
                                  "travel_time_s": arista["travel_time_s"],
                                  "distance_m": arista["distance_m"]
                                  })

        anterior = actual
    aristas_q = al.size(aristas)
    tiempo_total += tiempo_signal

    if aristas_q > 20:
        aristas_first = first_last(aristas, 10, True)
        aristas_last = first_last(aristas, 10, False)
        aristas = aristas_first
        for i in range(al.size(aristas_last)):
            al.add_last(aristas, al.get_element(aristas_last, i))

    result = {
        "total_distance_m": dist_total,
        "total_time_s": tiempo_total,
        "signal_time_s": tiempo_signal,
        "num_edges": aristas_q,
        "edges": aristas
    }
    return result

def req_6(catalog, origen, destino):
    """
    Retorna el resultado del requerimiento 6
    """
    inicio = get_time()
    grafo = catalog["directed"]
    resultado = {"found": False}

    if (G.contains_vertex(grafo, origen)  and G.contains_vertex(grafo, destino)):

        bfs_busqueda = bfs.bfs(grafo, destino)
        if bfs.has_path_to(origen, bfs_busqueda):
            grafo_tiempo = graph_time_signals(catalog, origen, destino)
            dj_busqueda = dj.dijkstra(grafo_tiempo, origen)

            if dj.has_path_to(destino, dj_busqueda):

                camino_ida = dj.path_to(destino, dj_busqueda)
                camino_regreso = bfs.path_to(origen, bfs_busqueda)
                ida = process_route(catalog, camino_ida, origen, destino)
                regreso = process_route(catalog, camino_regreso, destino, origen)

    tiempo_ejec = delta_time(inicio, get_time())
                
    resultado = {   
                    "time_ms": tiempo_ejec,
                    "found": True,
                    "ida": ida,
                    "regreso": regreso
                }

    return resultado



# Funciones para medir tiempos de ejecucion

def get_time():
    """
    devuelve el instante tiempo de procesamiento en milisegundos
    """
    return float(time.perf_counter()*1000)


def delta_time(start, end):
    """
    devuelve la diferencia entre tiempos de procesamiento muestreados
    """
    elapsed = float(end - start)
    return elapsed
