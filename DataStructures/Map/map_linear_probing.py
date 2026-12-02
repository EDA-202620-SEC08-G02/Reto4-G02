import random
from DataStructures.Map import map_functions as mf
from DataStructures.Map import map_entry as me
from DataStructures.List import array_list as al

def new_map(num_elements, load_factor, prime=109345121):
    lista= al.new_list()
    capacity=mf.next_prime(int(num_elements/ load_factor))
    for i in range(capacity):
        al.add_last(lista, me.new_entry(None, None))
	
    tabla= {
        "prime": prime,
        "capacity": capacity,
        "scale": random.randint(1, prime - 1),
        "shift": random.randint(0, prime - 1),
        "table": lista,
        "current_factor": 0,
        "limit_factor": load_factor,
        "size": 0
    }
    return tabla

def put(my_map, key, value):
    pos = mf.hash_value(my_map, key)
    found, slot = find_slot(my_map, key, pos)

    tabla = my_map["table"]
    entrada = al.get_element(tabla, slot)

    if found:
        me.set_value(entrada, value)
    else:
        me.set_key(entrada, key)
        me.set_value(entrada, value)
        my_map["size"] += 1
        my_map["current_factor"] = my_map["size"] / my_map["capacity"]

        if my_map["current_factor"] >= my_map["limit_factor"]:
            my_map = rehash(my_map)

    return my_map

def contains(my_map, key):
    pos = mf.hash_value(my_map, key)

    found, slot = find_slot(my_map, key, pos)

    return found

def get(my_map, key):
    pos = mf.hash_value(my_map,key)
    
    found, slot = find_slot(my_map,key,pos)
    if found:
        entrada = al.get_element(my_map["table"], slot)
        return me.get_value(entrada)
    return None

def remove(my_map, key):
    pos = mf.hash_value(my_map, key)

    found, slot = find_slot(my_map, key, pos)

    if found:
        entrada = al.get_element(my_map["table"], slot)

        me.set_key(entrada, "__EMPTY__")
        me.set_value(entrada, "__EMPTY__")

        my_map["size"] -= 1
        my_map["current_factor"] = my_map["size"] / my_map["capacity"]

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
        entrada = al.get_element(tabla, i)
        llave = me.get_key(entrada)

        if llave is not None and llave != "__EMPTY__":
            al.add_last(llaves, llave)
    return llaves

def value_set(my_map):
    valores = al.new_list()
    tabla = my_map["table"]
    
    for i in range(my_map["capacity"]):
        entrada = al.get_element(tabla,i)
        llave = me.get_key(entrada)
        
        if llave is not None and llave != "__EMPTY__":
            valor = me.get_value (entrada)
            al.add_last (valores, valor)
    return valores

def is_available(table, pos):
   entry = al.get_element(table, pos)
   if me.get_key(entry) is None or me.get_key(entry) == "__EMPTY__":
      return True
   return False

def default_compare(key, entry):
   if key == me.get_key(entry):
      return 0
   elif key > me.get_key(entry):
      return 1
   return -1

def find_slot(my_map, key, hash_value):
    first_avail = None
    tabla = my_map["table"]
    capacity = my_map["capacity"]
    revisadas = 0

    while revisadas < capacity:
        entry = al.get_element(tabla, hash_value)
        if is_available(tabla, hash_value):
            if first_avail is None:
                first_avail = hash_value
            if me.get_key(entry) is None:
                return (False, first_avail)
        elif default_compare(key, entry) == 0:
            return (True, hash_value)
        hash_value = (hash_value + 1) % capacity
        revisadas += 1

    return (False, first_avail)
        
def rehash(my_map):
    ant_tabla = my_map["table"]
    ant_capacity = my_map["capacity"]

    new_capacity = mf.next_prime(ant_capacity * 2)

    nueva_lista = al.new_list()
    for i in range(new_capacity):
        al.add_last(nueva_lista, me.new_entry(None, None))

    my_map["capacity"] = new_capacity
    my_map["table"] = nueva_lista
    my_map["size"] = 0
    my_map["current_factor"] = 0

    for i in range(ant_capacity):
        entry = al.get_element(ant_tabla, i)
        key = me.get_key(entry)

        if key is not None and key != "__EMPTY__":
            put(my_map, key, me.get_value(entry))

    return my_map