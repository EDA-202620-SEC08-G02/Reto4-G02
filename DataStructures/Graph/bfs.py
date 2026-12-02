from DataStructures.Map import map_linear_probing as lp
from DataStructures.Graph import digraph as G
from DataStructures.List import array_list as al
from DataStructures.Queue import queue as qu
from DataStructures.Stack import stack as st


def bfs(my_graph, source):
    visited_map = lp.new_map(G.order(my_graph), 0.5)
    visited_map = lp.put(visited_map, source,
                         {"edge_from": None, "dist_to": 0})
    visited_map = bfs_vertex(my_graph, source, visited_map)
    return visited_map

def bfs_vertex(my_graph, source, visited_map):
    queue = qu.new_queue()
    qu.enqueue(queue, source)

    while not qu.is_empty(queue):
        vertice = qu.dequeue(queue)
        dist = lp.get(visited_map, vertice)["dist_to"]
        adjacentes = G.adjacents(my_graph, vertice)
        for i in range(al.size(adjacentes)):
            vecino = al.get_element(adjacentes, i)
            if not lp.contains(visited_map, vecino):
                visited_map = lp.put(visited_map, vecino,{"edge_from": vertice,"dist_to": dist + 1})
                qu.enqueue(queue, vecino)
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
        info = lp.get(visited_map, actual)
        actual = info["edge_from"]

    return camino