from DataStructures.Priority_queue import pq_entry as pqe
from DataStructures.List import array_list as al


def default_compare_higher_value(father_node, child_node):
    if pqe.get_priority(father_node) >= pqe.get_priority(child_node):
        return True
    return False

def default_compare_lower_value(father_node, child_node):
    if pqe.get_priority(father_node) <= pqe.get_priority(child_node):
        return True
    return False

def exchange(my_heap, i, j):
    elementos = my_heap["elements"]["elements"]
    elementos[i], elementos[j] = elementos[j], elementos[i]
 
 
def priority(my_heap, parent, child):
    return my_heap["cmp_function"](parent, child)
 
 
def size(my_heap):
    return my_heap["size"]
 
 
def is_empty(my_heap):
    return size(my_heap) == 0
 
 
def swim(my_heap, pos):
    elementos = my_heap["elements"]["elements"]
    while pos > 1:
        padre = pos // 2
        if priority(my_heap, elementos[padre], elementos[pos]):
            break
        exchange(my_heap, padre, pos)
        pos = padre
 
 
def insert(my_heap, priority_value, value):
    entrada = pqe.new_pq_entry(priority_value, value)
    my_heap["elements"]["elements"].append(entrada)
    my_heap["elements"]["size"] += 1
    my_heap["size"] += 1
    swim(my_heap, my_heap["size"])
    return my_heap
 
 
def sink(my_heap, pos):
    elementos = my_heap["elements"]["elements"]
    size_h = my_heap["size"]
 
    while 2 * pos <= size_h:
        mejor_hijo = 2 * pos
        derecha = mejor_hijo + 1
 
        if derecha <= size_h and not priority(my_heap, elementos[mejor_hijo], elementos[derecha]):
            mejor_hijo = derecha
 
        if priority(my_heap, elementos[pos], elementos[mejor_hijo]):
            break
 
        exchange(my_heap, pos, mejor_hijo)
        pos = mejor_hijo
 
 
def remove(my_heap):
    if is_empty(my_heap):
        return None
 
    elementos = my_heap["elements"]["elements"]
    primero = elementos[1]
 
    exchange(my_heap, 1, my_heap["size"])
    elementos.pop()
    my_heap["elements"]["size"] -= 1
    my_heap["size"] -= 1
 
    sink(my_heap, 1)
 
    return pqe.get_value(primero)
 
 
def get_first_priority(my_heap):
    if is_empty(my_heap):
        return None
    return pqe.get_value(my_heap["elements"]["elements"][1])
 
 
def is_present_value(my_heap, value):
    elementos = my_heap["elements"]["elements"]
    for i in range(1, my_heap["size"] + 1):
        if pqe.get_value(elementos[i]) == value:
            return i
    return -1
 
 
def contains(my_heap, value):
    return is_present_value(my_heap, value) != -1
 
 
def improve_priority(my_heap, new_priority, value):
    pos = is_present_value(my_heap, value)
    if pos == -1:
        return my_heap
 
    elementos = my_heap["elements"]["elements"]
    pqe.set_priority(elementos[pos], new_priority)
 
    swim(my_heap, pos)
    sink(my_heap, pos)
 
    return my_heap
 
 
def new_heap(is_min_pq=True):
    heap = {
        "elements": {
            "elements": [None],
            "size": 1
        },
        "size": 0,
        "cmp_function": None
    }
 
    if is_min_pq:
        heap["cmp_function"] = default_compare_lower_value
    else:
        heap["cmp_function"] = default_compare_higher_value
 
    return heap