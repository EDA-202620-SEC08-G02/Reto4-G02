from DataStructures.Map import map_linear_probing as lp
from DataStructures.Graph import digraph as G
from DataStructures.List import array_list as al
from DataStructures.Stack import stack as st


def dfs_vertex(my_graph, vertex, visited_map):
    adjacentes = G.adjacents(my_graph, vertex)
    for i in range(al.size(adjacentes)):
        vecino = al.get_element(adjacentes, i)
        if not lp.contains(visited_map, vecino):
            visited_map = lp.put(visited_map, vecino,
                                 {"marked": True, "edge_from": vertex})
            visited_map = dfs_vertex(my_graph, vecino, visited_map)
    return visited_map


def dfs(my_graph, source):
    visited_map = lp.new_map(G.order(my_graph), 0.5)
    visited_map = lp.put(visited_map, source,
                         {"marked": True, "edge_from": None})
    visited_map = dfs_vertex(my_graph, source, visited_map)
    return visited_map


def has_path_to(key_v, visited_map):
    return lp.contains(visited_map, key_v)


def path_to(key_v, visited_map):
    if not has_path_to(key_v, visited_map):
        return None

    camino = st.new_stack()
    actual = key_v
    while actual is not None:
        st.push(camino, actual)
        actual = lp.get(visited_map, actual)["edge_from"]
    return camino