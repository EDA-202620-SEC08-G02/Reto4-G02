from DataStructures.Map import map_linear_probing as lp
from DataStructures.Graph import digraph as G
from DataStructures.List import array_list as al
from DataStructures.Graph import edge as edg
from DataStructures.Graph import dijsktra_structure as ds
from DataStructures.Priority_queue import priority_queue as pq
from DataStructures.Stack import stack as st


def dijkstra(my_graph, source):
    structure = ds.new_dijsktra_structure(source, G.order(my_graph))
    visited_map = structure["visited"]
    heap = structure["pq"]

    vertices = G.vertices(my_graph)
    for i in range(al.size(vertices)):
        v = al.get_element(vertices, i)
        visited_map = lp.put(visited_map, v, {"marked": False, "edge_from": None, "dist_to": float("inf")})

    lp.get(visited_map, source)["dist_to"] = 0
    heap = pq.insert(heap, 0, source)

    while not pq.is_empty(heap):
        vertice = pq.remove(heap)
        info_vertice = lp.get(visited_map, vertice)
        if not info_vertice["marked"]:
            info_vertice["marked"] = True
            dist = info_vertice["dist_to"]
            aristas = G.edges_vertex(my_graph, vertice)
            for i in range(al.size(aristas)):
                arista = al.get_element(aristas, i)
                vecino = edg.to(arista)
                new_dist = dist + edg.weight(arista)
                info = lp.get(visited_map, vecino)
                if new_dist < info["dist_to"]:
                    info["edge_from"] = vertice
                    info["dist_to"] = new_dist
                    if pq.contains(heap, vecino):
                        heap = pq.improve_priority(heap, new_dist, vecino)
                    else:
                        heap = pq.insert(heap, new_dist, vecino)

    structure["visited"] = visited_map
    structure["pq"] = heap
    return structure

def dist_to(key_v, aux_structure):
    info = lp.get(aux_structure["visited"], key_v)
    if info is None:
        return float("inf")
    return info["dist_to"]

def has_path_to(key_v, aux_structure):
    info = lp.get(aux_structure["visited"], key_v)
    return info is not None and info["marked"]

def path_to(key_v, aux_structure):
    if not has_path_to(key_v, aux_structure):
        return None

    path = st.new_stack()
    current = key_v
    while current is not None:
        st.push(path, current)
        current = lp.get(aux_structure["visited"], current)["edge_from"]
    return path
