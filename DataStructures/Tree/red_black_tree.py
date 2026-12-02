from DataStructures.Tree import rbt_node as node
from DataStructures.List import single_linked_list as sll

def new_map():
    return {
        "root": None,
        "type": "RBT"
    }

def default_compare(key, element):
    element_key = element["key"] 
    if key == element_key:
        return 0
    elif key > element_key:
        return 1
    else:
        return -1
    
def is_red(current):
    return current is not None and node.is_red(current)

def insert_node(root, key, value):
    if root is None:
        root = node.new_node(key, value, color=node.RED)
    else:
        comp = default_compare(key, root)
        if comp < 0:
            root["left"] = insert_node(root["left"], key, value)
        elif comp > 0:
            root["right"] = insert_node(root["right"], key, value)
        else:
            root["value"] = value

        if is_red(root["right"]) and not is_red(root["left"]):
            root = rotate_left(root)
        if is_red(root["left"]) and is_red(root["left"]["left"]):
            root = rotate_right(root)
        if is_red(root["left"]) and is_red(root["right"]):
            root = flip_colors(root)

        root["size"] = 1
        if root["left"] is not None:
            root["size"] += root["left"]["size"]
        if root["right"] is not None:
            root["size"] += root["right"]["size"]
    return root

def rotate_left(node_rbt):
    if node_rbt is None or node_rbt["right"] is None:
        return node_rbt
    x = node_rbt
    y = x["right"]
    x["right"] = y["left"]
    y["left"] = x
    
    y["color"] = x["color"]
    x["color"] = 0
    
    y["size"] = x["size"]
    x["size"] = 1
    if x["left"]:
        x["size"] += x["left"]["size"]
    if x["right"]:
        x["size"] += x["right"]["size"]
    return y

def rotate_right(node_rbt):
    if node_rbt is None or node_rbt["left"] is None:
        return node_rbt
    x = node_rbt
    y = x["left"]
    x["left"] = y["right"]
    y["right"] = x
    
    y["color"] = x["color"]
    x["color"] = 0
    
    y["size"] = x["size"]
    x["size"] = 1
    if x["left"]:
        x["size"] += x["left"]["size"]
    if x["right"]:
        x["size"] += x["right"]["size"]
    return y

def flip_node_color(node_rbt):
    if node_rbt is None:
        return node_rbt
    node_rbt["color"] = 1 - node_rbt["color"]
    return node_rbt

def flip_colors(node_rbt):
    if node_rbt is None:
        return node_rbt
    node_rbt["color"] = 1 - node_rbt["color"]
    if node_rbt["left"]:
        node_rbt["left"]["color"] = 1 - node_rbt["left"]["color"]
    if node_rbt["right"]:
        node_rbt["right"]["color"] = 1 - node_rbt["right"]["color"]
    return node_rbt
    
def put(my_rbt, key, value):
    root = insert_node(my_rbt["root"], key, value)
    root["color"] = 1
    my_rbt["root"] = root
    return my_rbt

def get_node(root,key):
    if root is None:
        return None
    if key == root["key"]:
        return root["value"]
    elif key < root["key"]:
        return get_node(root["left"], key)
    else:
        return get_node(root["right"], key)
    
def get(my_rbt,key):
    return get_node(my_rbt["root"],key)

def contains(my_rbt, key):
    current = my_rbt["root"]
    found = False
    while current is not None and not found:
        comp = default_compare(key, current)
        if comp == 0:
            found = True
        elif comp < 0:
            current = current["left"]
        else:
            current = current["right"]
    return found
    
def size_tree(root):
    if root is None:
        return 0
    return 1 + size_tree(root["left"]) + size_tree(root["right"])

def size(my_rbt):
    return size_tree(my_rbt["root"])

def is_empty(my_rbt):
    return size(my_rbt) == 0

def key_set_tree(root, key_list):
    if root is not None:
        key_set_tree(root["left"], key_list)
        sll.add_last(key_list,root["key"])
        key_set_tree(root["right"], key_list)
    return key_list

def key_set(my_rbt):
    key_list = sll.new_list()
    key_set_tree(my_rbt["root"], key_list)
    return key_list

def value_set_tree(root, value_list):
    if root is not None:
        value_set_tree(root["left"], value_list)
        sll.add_last(value_list, root["value"])
        value_set_tree(root["right"], value_list)
    return value_list

def value_set(my_rbt):
    value_list = sll.new_list()
    value_set_tree(my_rbt["root"], value_list)
    return value_list

def get_min_node(root):
    if root is None:
        return None
    if root["left"] is None:
        return root["key"]
    return get_min_node(root["left"])

def get_min(my_rbt):
    return get_min_node(my_rbt["root"])

def get_max_node(root):
    if root is None:
        return None
    if root["right"] is None:
        return root["key"]
    return get_max_node(root["right"])

def get_max(my_rbt):
    return get_max_node(my_rbt["root"])

def height_tree(root):
    if root is None:
        return 0
    left_height = height_tree(root["left"])
    right_height = height_tree(root["right"])
    return max(left_height, right_height) + 1

def height(my_rbt):
    return height_tree(my_rbt["root"])

def keys_range(root, key_initial, key_final, list_key):
    if root is None:
        return list_key
    comp_initial = default_compare(key_initial, root)
    comp_final = default_compare(key_final, root)
    if comp_initial < 0:
        keys_range(root["left"], key_initial, key_final, list_key)
    if comp_initial <= 0 and comp_final >= 0:
        sll.add_last(list_key, root["key"])
    if comp_final > 0:
        keys_range(root["right"], key_initial, key_final, list_key)
    return list_key

def keys(my_rbt, key_initial, key_final):
    list_key = sll.new_list()
    keys_range(my_rbt["root"], key_initial, key_final, list_key)
    return list_key

def values_range(root, key_initial, key_final, value_list):
    if root is None:
        return value_list
    comp_initial = default_compare(key_initial, root)
    comp_final = default_compare(key_final, root)
    if comp_initial < 0:
        values_range(root["left"], key_initial, key_final, value_list)
    if comp_initial <= 0 and comp_final >= 0:
        sll.add_last(value_list, root["value"])
    if comp_final > 0:
        values_range(root["right"], key_initial, key_final, value_list)
    return value_list

def values(my_rbt, key_initial, key_final):
    value_list = sll.new_list()
    values_range(my_rbt["root"], key_initial, key_final, value_list)
    return value_list