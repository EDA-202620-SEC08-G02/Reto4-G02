from DataStructures.Tree import bst_node as node
from DataStructures.List import single_linked_list as sll


def new_map ():
    arbol = {
        "root":None
    }
    return arbol

def insert_node (root, key, value):
    if root is None:
        return node.new_node(key, value)
    else:
        if key < root["key"]:
            root["left"] = insert_node(root["left"], key, value)
        elif key > root["key"]:
            root["right"] = insert_node(root["right"], key, value)
        else:
            root["value"] = value
        root["size"] = 1 + size_tree(root["left"]) + size_tree(root["right"])
    return root

def size_tree (root):
    if root is None:
        return 0
    return root["size"]

def get_node (root, key):
    if root is None:
        return None 
    if key == root["key"]:
        return root
    elif key < root["key"]:
        return get_node(root["left"], key)
    else:
        return get_node(root["right"], key)

def default_compare(key, element):
   if key == node.get_key(element):
      return 0
   elif key > node.get_key(element):
      return 1
   return -1

def put(my_bst, key, value):
    my_bst['root']=insert_node(my_bst['root'], key, value)
    return my_bst

def size(my_bst):
    return size_tree(my_bst['root'])

def get(my_bst, key):
    nodo=get_node(my_bst['root'], key)
    if nodo==None:
        return None
    else:
        return nodo["value"]

def is_empty (my_bst):
    return my_bst["root"] is None
    
def contains (my_bst, key):
    return get_node(my_bst["root"], key) is not None

def key_set_tree (root):
    llaves = sll.new_list()
    if root is None:
        return llaves
    llaves_izq = key_set_tree(root["left"])
    nodo = llaves_izq["first"]
    while nodo is not None:
        sll.add_last(llaves, nodo["info"])
        nodo = nodo["next"]
    sll.add_last(llaves, root["key"])
    llaves_der = key_set_tree(root["right"])
    nodo = llaves_der["first"]
    while nodo is not None:
        sll.add_last(llaves, nodo["info"])
        nodo = nodo["next"]
    return llaves

def key_set (my_bst):
    return key_set_tree(my_bst["root"])

def value_set_tree (root):
    valores = sll.new_list()
    if root is None:
        return valores
    left_values = value_set_tree(root["left"])
    nodo = left_values["first"]
    while nodo is not None:
        sll.add_last(valores, nodo["info"])
        nodo = nodo["next"]
    sll.add_last(valores, root["value"])
    right_values = value_set_tree(root["right"])
    nodo = right_values["first"]
    while nodo is not None:
        sll.add_last(valores, nodo["info"])
        nodo = nodo["next"]
    return valores

def value_set (my_bst):
    return value_set_tree(my_bst["root"])

def values_range_tree (root, key_low, key_high, valores):
    if root is None:
        return valores
    if key_low < root["key"]:
        values_range_tree(root["left"], key_low, key_high, valores)
    if key_low <= root["key"] <= key_high:
        sll.add_last(valores, root["value"])
    if root["key"] < key_high:
        values_range_tree(root["right"], key_low, key_high, valores)
    return valores

def values (my_bst, key_low, key_high):
    return values_range_tree(my_bst["root"], key_low, key_high, sll.new_list())

def get_min_node (root):
    if root is None:
        return None 
    while root ["left"] is not None:
        root = root["left"]
    return root

def get_max_node (root):
    if root is None:
        return None 
    while root["right"] is not None:
        root = root["right"]
    return root 
    
def get_min (my_bst):
    nodo = get_min_node(my_bst["root"])
    if nodo is None:
        return None
    return nodo ["key"]

def get_max (my_bst):
    nodo = get_max_node(my_bst["root"])
    if nodo is None:
        return None
    return nodo ["key"]

def delete_min_tree (root):
    if root is None:
        return None 
    if root["left"] is None:
        return root["right"]
    root["left"] = delete_min_tree(root["left"])
    root["size"] = 1 + size_tree(root["left"]) + size_tree(root["right"])
    return root

def delete_min (my_bst):
    my_bst["root"] = delete_min_tree(my_bst["root"])
    return my_bst

def delete_max_tree (root):
    if root is None:
        return None
    if root["right"] is None:
        return root["left"]
    root["right"] = delete_max_tree(root["right"])
    root["size"] = 1 + size_tree(root["left"]) + size_tree(root["right"])
    return root

def delete_max (my_bst):
    my_bst["root"] = delete_max_tree(my_bst["root"])
    return my_bst

def height_tree (root):
    if root is None:
        return 0
    izq = height_tree(root["left"])
    der = height_tree(root["right"])
    return 1 + max (izq, der)

def height (my_bst):
    return height_tree(my_bst["root"])

def keys_range_tree (root, key_low, key_high):
    llaves = sll.new_list()
    if root is None:
        return llaves
    if root["key"] > key_low:
        left = keys_range_tree(root["left"], key_low, key_high)
        nodo = left["first"]
        while nodo is not None:
            sll.add_last(llaves, nodo["info"])
            nodo = nodo["next"]
    if key_low <= root["key"] <= key_high:
        sll.add_last(llaves, root["key"])
    if root["key"] < key_high:
        right = keys_range_tree(root["right"], key_low, key_high)
        nodo = right["first"]
        while nodo is not None:
            sll.add_last(llaves, nodo["info"])
            nodo = nodo["next"]
    return llaves

def keys (my_bst, key_low, key_high):
    keys =keys_range_tree(my_bst["root"], key_low, key_high)
    return keys

def values_range_tree (root, key_low, key_high, valores):
    if root is None:
        return valores
    if key_low < root["key"]:
        values_range_tree(root["left"], key_low, key_high, valores)
    if key_low <= root["key"] <= key_high:
        sll.add_last(valores, root["value"])
    if root["key"] < key_high:
        values_range_tree(root["right"], key_low, key_high, valores)
    return valores

def values (my_bst, key_low, key_high):
    return values_range_tree(my_bst["root"], key_low, key_high, sll.new_list())
