import random
from DataStructures.List import array_list as al
from DataStructures.List import single_linked_list as sl
from DataStructures.Map import map_functions as mf
from DataStructures.Map import map_entry as me


def new_map(num_elements, load_factor, prime=109345121):
    capacity = mf.next_prime(int(num_elements / load_factor))
    if capacity < 1:
        capacity = 1

    tabla = al.new_list()
    for i in range(capacity):
        al.add_last(tabla, sl.new_list())

    my_map = {
        "prime": prime,
        "capacity": capacity,
        "scale": random.randint(1, prime - 1),
        "shift": random.randint(0, prime - 1),
        "table": tabla,
        "current_factor": 0,
        "limit_factor": load_factor,
        "size": 0
    }
    return my_map

def put(my_map, key, value):
    pos = mf.hash_value(my_map, key)
    bucket = al.get_element(my_map["table"], pos)
    nodo = bucket["first"]

    while nodo is not None:
        entry = nodo["info"]
        if me.get_key(entry) == key:
            me.set_value(entry, value)
            return my_map
        nodo = nodo["next"]

    new_entry = me.new_entry(key, value)
    sl.add_last(bucket, new_entry)
    my_map["size"] += 1
    my_map["current_factor"] = my_map["size"] / my_map["capacity"]
    if my_map["current_factor"] > my_map["limit_factor"]:
        return rehash(my_map)

    return my_map

def contains(my_map, key):
    pos = mf.hash_value(my_map, key)
    bucket = al.get_element(my_map["table"], pos)
    nodo = bucket["first"]

    while nodo is not None:
        entry = nodo["info"]
        if me.get_key(entry) == key:
            return True
        nodo = nodo["next"]

    return False

def get(my_map, key):
    pos = mf.hash_value(my_map, key)
    bucket = al.get_element(my_map["table"], pos)
    nodo = bucket["first"]

    while nodo is not None:
        entry = nodo["info"]
        if me.get_key(entry) == key:
            return me.get_value(entry)
        nodo = nodo["next"]
    return None

def remove(my_map, key):
    pos = mf.hash_value(my_map, key)
    bucket = al.get_element(my_map["table"], pos)
    prev = None
    nodo = bucket["first"]

    while nodo is not None:
        entry = nodo["info"]
        if me.get_key(entry) == key:
            if prev is None:
                bucket["first"] = nodo["next"]
            else:
                prev["next"] = nodo["next"]
            if nodo is bucket["last"]:
                bucket["last"] = prev

            bucket["size"] -= 1
            my_map["size"] -= 1
            my_map["current_factor"] = my_map["size"] / my_map["capacity"]
            return my_map

        prev = nodo
        nodo = nodo["next"]
    return my_map

def size(my_map):
    return my_map["size"]

def is_empty(my_map):
    vacia = False
    if my_map["size"] == 0:
        vacia = True
    return vacia

def key_set(my_map):
    llaves = al.new_list()
    tabla = my_map["table"]

    for i in range(my_map["capacity"]):
        bucket = al.get_element(tabla, i)
        nodo = bucket["first"]

        while nodo is not None:
            entrada = nodo["info"]
            llave = me.get_key(entrada)
            al.add_last(llaves, llave)
            nodo = nodo["next"]
    return llaves

def value_set(my_map):
    valores = al.new_list()
    tabla = my_map["table"]

    for i in range(my_map["capacity"]):
        bucket = al.get_element(tabla, i)
        nodo = bucket["first"]

        while nodo is not None:
            entrada = nodo["info"]
            valor = me.get_value(entrada)
            al.add_last(valores, valor)
            nodo = nodo["next"]
    return valores

def rehash(my_map):
    old_table = my_map["table"]
    old_capacity = my_map["capacity"]
    new_capacity = mf.next_prime(old_capacity * 2)

    nueva_tabla = al.new_list()
    for _ in range(new_capacity):
        al.add_last(nueva_tabla, sl.new_list())

    my_map["table"] = nueva_tabla
    my_map["capacity"] = new_capacity
    my_map["size"] = 0

    for i in range(old_capacity):
        nodo = al.get_element(old_table, i)["first"]
        while nodo is not None:
            entry = nodo["info"]
            pos = mf.hash_value(my_map, me.get_key(entry))
            sl.add_last(al.get_element(nueva_tabla, pos), entry)
            my_map["size"] += 1
            nodo = nodo["next"]

    my_map["current_factor"] = my_map["size"] / my_map["capacity"]
    return my_map