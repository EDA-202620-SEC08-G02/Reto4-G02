from DataStructures.Graph import edge as edg
from DataStructures.Graph import vertex as vtx
from DataStructures.Map import map_linear_probing as lp

def new_graph(order):
    graph = {
        "vertices": lp.new_map(order, 0.5),
        "num_edges": 0,
    }
    return graph


def insert_vertex(my_graph, key_u, info_u):
    vertex = vtx.new_vertex(key_u, info_u)
    my_graph["vertices"] = lp.put(my_graph["vertices"], key_u, vertex)
    return my_graph


def add_edge(my_graph, key_u, key_v, weight=1.0):
    vertice_u = lp.get(my_graph["vertices"], key_u)
    if vertice_u is None:
        raise Exception("El vertice u no existe")

    vertice_v = lp.get(my_graph["vertices"], key_v)
    if vertice_v is None:
        raise Exception("El vertice v no existe")

    if lp.get(vertice_u["adjacents"], key_v) is None:
        my_graph["num_edges"] += 1

    arista = edg.new_edge(key_v, weight)
    vertice_u["adjacents"] = lp.put(vertice_u["adjacents"], key_v, arista)
    return my_graph


def contains_vertex(my_graph, key_u):
    return lp.contains(my_graph["vertices"], key_u)


def order(my_graph):
    return lp.size(my_graph["vertices"])


def size(my_graph):
    return my_graph["num_edges"]


def degree(my_graph, key_u):
    vertice = lp.get(my_graph["vertices"], key_u)
    if vertice is None:
        raise Exception("El vertice no existe")
    return lp.size(vertice["adjacents"])


def adjacents(my_graph, key_u):
    vertice = lp.get(my_graph["vertices"], key_u)
    if vertice is None:
        raise Exception("El vertice no existe")
    return lp.key_set(vertice["adjacents"])


def vertices(my_graph):
    return lp.key_set(my_graph["vertices"])


def edges_vertex(my_graph, key_u):
    vertice = lp.get(my_graph["vertices"], key_u)
    if vertice is None:
        raise Exception("El vertice no existe")
    return lp.value_set(vertice["adjacents"])


def get_vertex(my_graph, key_u):
    return lp.get(my_graph["vertices"], key_u)


def update_vertex_info(my_graph, key_u, new_info_u):
    vertice = lp.get(my_graph["vertices"], key_u)
    if vertice is not None:
        vertice["value"] = new_info_u
    return my_graph


def get_vertex_information(my_graph, key_u):
    vertice = lp.get(my_graph["vertices"], key_u)
    if vertice is None:
        raise Exception("El vertice no existe")
    return vertice["value"]