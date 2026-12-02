from DataStructures.Map import map_linear_probing as lp
from DataStructures.Graph import digraph as G
from DataStructures.Graph import edge as edg
from DataStructures.Graph import prim_structure as ps
from DataStructures.List import array_list as al
from DataStructures.Priority_queue import priority_queue as pq


def visit(my_graph, aux_structure, key_v):
    aux_structure["marked"] = lp.put(aux_structure["marked"], key_v, True)
    aristas = G.edges_vertex(my_graph, key_v)
    for i in range(al.size(aristas)):
        arista = al.get_element(aristas, i)
        vecino = edg.to(arista)
        if not lp.contains(aux_structure["marked"], vecino):
            pq.insert(aux_structure["pq"], edg.weight(arista), {"from": key_v, "to": vecino, "weight": edg.weight(arista)})
    return aux_structure


def prim_mst(my_graph, source):
    aux_structure = ps.new_prim_structure(source, G.order(my_graph))
    aux_structure = visit(my_graph, aux_structure, source)

    while not pq.is_empty(aux_structure["pq"]):
        arista = pq.remove(aux_structure["pq"])
        destino = arista["to"]
        if not lp.contains(aux_structure["marked"], destino):
            aux_structure["edge_from"] = lp.put(aux_structure["edge_from"], destino, arista["from"])
            aux_structure["dist_to"] = lp.put(aux_structure["dist_to"], destino, arista["weight"])
            aux_structure = visit(my_graph, aux_structure, destino)
    return aux_structure


def edges_mst(my_graph, aux_structure):
    arcos = al.new_list()
    vertices = lp.key_set(aux_structure["edge_from"])
    for i in range(al.size(vertices)):
        vertice = al.get_element(vertices, i)
        al.add_last(arcos, {"from": lp.get(aux_structure["edge_from"], vertice), "to": vertice, "weight": lp.get(aux_structure["dist_to"], vertice)})
    return arcos


def weight_mst(my_graph, aux_structure):
    total = 0.0
    pesos = lp.value_set(aux_structure["dist_to"])
    for i in range(al.size(pesos)):
        total += al.get_element(pesos, i)
    return total