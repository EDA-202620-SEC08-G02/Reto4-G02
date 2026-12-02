import time
import csv
import os
from DataStructures.Graph import digraph as G
from DataStructures.Map import map_linear_probing as mp
from DataStructures.List import array_list as al
from DataStructures.Priority_queue import priority_queue as pq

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

    filename = str(filename).strip().zfill(2)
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


def req_1(catalog):
    """
    Retorna el resultado del requerimiento 1
    """
    # TODO: Modificar el requerimiento 1
    pass


def req_2(catalog):
    """
    Retorna el resultado del requerimiento 2
    """
    # TODO: Modificar el requerimiento 2
    pass

def pq_new():
    return pq.new_heap(True)       

def pq_push(heap, priority, value):
    pq.insert(heap, priority, value)

def pq_pop(heap):
    r = pq.remove(heap)
    if isinstance(r, dict) and "value" in r:
        r = r["value"]
    return r

def pq_empty(heap):
    return pq.is_empty(heap)

def dijkstra(catalog, source, criterio):
    graph = catalog["directed"]
    info = mp.new_map(G.order(graph), 0.5)
    mp.put(info, source, {"dist": 0.0, "edge": None, "hops": 0, "done": False})
    heap = pq_new()
    pq_push(heap, 0.0, source)

    while not pq_empty(heap):
        u = pq_pop(heap)
        iu = mp.get(info, u)
        if not iu["done"]:
            adj = G.adjacents(graph, u)
            for i in range(al.size(adj)):
                v = al.get_element(adj, i)
                e = mp.get(catalog["edges"], edge_key(u, v))
                nd = iu["dist"] + e[criterio]
                iv = mp.get(info, v)
                if iv is None:
                    mp.put(info, v, {"dist": nd, "edge": e, "hops": iu["hops"] + 1, "done": False})
                    pq_push(heap, nd, v)
                elif (not iv["done"]) and nd < iv["dist"]:
                    iv["dist"] = nd
                    iv["edge"] = e
                    iv["hops"] = iu["hops"] + 1
                    pq_push(heap, nd, v)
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


def req_5(catalog):
    """
    Retorna el resultado del requerimiento 5
    """
    # TODO: Modificar el requerimiento 5
    pass

def req_6(catalog):
    """
    Retorna el resultado del requerimiento 6
    """
    # TODO: Modificar el requerimiento 6
    pass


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
