from DataStructures.Map import map_linear_probing as lp
from DataStructures.Graph import digraph as G
from DataStructures.Graph import dfo_structure as ds
from DataStructures.List import array_list as al
from DataStructures.Queue import queue as qu
from DataStructures.Stack import stack as st


def dfs_vertex(my_graph, key_v, aux_structure):
    pila = st.new_stack()
    aux_structure["marked"] = lp.put(aux_structure["marked"], key_v, True)
    qu.enqueue(aux_structure["pre"], key_v)
    st.push(pila, {"vertex": key_v, "adj": G.adjacents(my_graph, key_v), "i": 0})

    while not st.is_empty(pila):
        frame = st.top(pila)
        if frame["i"] < al.size(frame["adj"]):
            vecino = al.get_element(frame["adj"], frame["i"])
            frame["i"] += 1
            if not lp.contains(aux_structure["marked"], vecino):
                aux_structure["marked"] = lp.put(aux_structure["marked"], vecino, True)
                qu.enqueue(aux_structure["pre"], vecino)
                st.push(pila, {"vertex": vecino,"adj": G.adjacents(my_graph, vecino), "i": 0})
        else:
            st.pop(pila)
            qu.enqueue(aux_structure["post"], frame["vertex"])
            st.push(aux_structure["reversepost"], frame["vertex"])
    return aux_structure


def dfo(my_graph):
    aux_structure = ds.new_dfo_structure(G.order(my_graph))

    vertices = G.vertices(my_graph)
    for i in range(al.size(vertices)):
        vertice = al.get_element(vertices, i)
        if not lp.contains(aux_structure["marked"], vertice):
            aux_structure = dfs_vertex(my_graph, vertice, aux_structure)
    return aux_structure