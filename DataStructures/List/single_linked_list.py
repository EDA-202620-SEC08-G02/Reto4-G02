def new_list():
    newlist = {
        "first": None,
        "last": None,
        "size": 0,
    }
    return newlist

def get_element(my_list, pos):
    searchpos = 0
    node = my_list["first"]
    while searchpos < pos:
        node = node["next"]
        searchpos += 1
    return node["info"]


def is_present(my_list, element, cmp_function):
    is_in_array = False
    temp = my_list["first"]
    count = 0

    while not is_in_array and temp is not None:
        if cmp_function(element, temp["info"]) == 0:
            is_in_array = True
        else:
            temp = temp["next"]
            count += 1

    if not is_in_array:
        count = -1
    return count

def add_first(my_list, element):
    new_node={
        'info': element,
        'next': my_list['first']
    }

    my_list['first']=new_node

    if my_list["size"]==0:
        my_list["last"]=new_node

    my_list['size']+=1
    return my_list

def add_last(my_list,element):
    new_node={
        'info': element,
        'next': None
    }
    if my_list["size"] == 0:
        my_list["first"] = new_node
        my_list["last"] = new_node
    else:
        my_list["last"]["next"] = new_node
        my_list["last"] = new_node
    my_list["size"]+=1
    return my_list

def size(my_list):
    if isinstance(my_list, dict) and "size" in my_list:
        return my_list["size"]
    return 0

def first_element(my_list):
    return my_list["first"]["info"]

def is_empty (my_list):
    if my_list["size"]==0:
        retorno=True
    else:
        retorno=False
    return retorno

def last_element(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    nodo = my_list['first']
    while nodo['next'] is not None:
        nodo = nodo['next']
    return nodo['info']

def delete_element(my_list,pos):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    if pos == 0:
        my_list['first'] = my_list['first']['next']
        if my_list['first'] is None:
            my_list['last'] = None
    else:
        nodo = my_list['first']
        for i in range(pos - 1):
            nodo = nodo['next']
        nodo['next'] = nodo['next']['next']
        if nodo['next'] is None:
            my_list['last'] = nodo
    my_list['size'] -= 1
    return my_list

def remove_first (my_list):
    if my_list["size"] == 0:
        raise IndexError("list index out of range")
    element=my_list["first"]["info"]
    my_list["first"]=my_list["first"]["next"]
    my_list["size"] -=1
    if my_list["size"] == 0:
        my_list["last"] = None
    return element

def remove_last (my_list):
    if my_list["size"] == 0:
        raise Exception('IndexError: list index out of range')
    element=my_list["last"]["info"]
    if my_list["size"] == 1:
        my_list["first"] = None
        my_list["last"] = None
    else:
        nodo = my_list["first"]
        while nodo["next"] is not my_list["last"]:
            nodo = nodo["next"]
        nodo["next"] = None
        my_list["last"] = nodo
    my_list["size"] -= 1
    return element

def insert_element(my_list,element,pos):
    if pos < 0 or pos > size(my_list):
        raise Exception('IndexError: list index out of range')
    new_node = {
        "info": element,
        "next": None
    }
    if my_list["size"] == 0:
        my_list["first"] = new_node
        my_list["last"] = new_node
    elif pos == 0:
        new_node["next"] = my_list["first"]
        my_list["first"] = new_node
    elif pos == my_list["size"]:
        my_list["last"]["next"] = new_node
        my_list["last"] = new_node
    else:
        nodo = my_list["first"]
        for i in range(pos - 1):
            nodo = nodo["next"]
        new_node["next"] = nodo["next"]
        nodo["next"] = new_node
    my_list["size"] += 1
    return my_list

def change_info(my_list,pos,new_info):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    nodo = my_list["first"]
    for i in range(pos):
        nodo = nodo["next"]
    nodo["info"] = new_info
    return my_list

def exchange(my_list, pos_1, pos_2):
    if (pos_1 < 0 or pos_1 >= size(my_list) or
            pos_2 < 0 or pos_2 >= size(my_list)):
        raise Exception("IndexError: list index out of range")
    nodo_1 = my_list["first"]
    for i in range(pos_1):
        nodo_1 = nodo_1["next"]
    nodo_2 = my_list["first"]
    for i in range(pos_2):
        nodo_2 = nodo_2["next"]
    temp = nodo_1["info"]
    nodo_1["info"] = nodo_2["info"]
    nodo_2["info"] = temp
    return my_list

def sub_list(my_list, pos, num_elements):
    if pos < 0 or pos >= size(my_list):
        raise Exception("IndexError: list index out of range")
    sublist = new_list()
    nodo = my_list["first"]
    for i in range(pos):
        nodo = nodo["next"]
    for i in range(num_elements):
        if nodo is None:
            break
        sublist = add_last(sublist, nodo["info"])
        nodo = nodo["next"]
    return sublist

def default_sort_criteria(element_1, element_2):
    is_sorted = False
    if element_1 < element_2:
        is_sorted = True 
    return is_sorted

def selection_sort(my_list, sort_crit):
    nodo = my_list["first"]
    while nodo != None:
        nodo_minimo = nodo
        nodo2 = nodo["next"]

        while nodo2 != None:
            if sort_crit(nodo2["info"], nodo_minimo["info"]):
                nodo_minimo = nodo2
            nodo2 = nodo2["next"]
        previo = nodo["info"]
        nodo["info"] = nodo_minimo["info"]
        nodo_minimo["info"] = previo
        nodo = nodo["next"]
    return my_list

def insertion_sort(my_list, sort_crit):
    lista_ordenada = None
    nodo = my_list["first"]
    while nodo != None:
        nodo2 = nodo["next"]   
        if lista_ordenada == None or sort_crit(nodo["info"], lista_ordenada["info"]):
            nodo["next"] = lista_ordenada
            lista_ordenada = nodo
        else:
            nodo_minimo = lista_ordenada
            while nodo_minimo["next"] != None and not sort_crit(nodo["info"], nodo_minimo["next"]["info"]):
                nodo_minimo = nodo_minimo["next"]
            nodo["next"] = nodo_minimo["next"]
            nodo_minimo["next"] = nodo
        nodo = nodo2

    my_list["first"] = lista_ordenada
    nodo = lista_ordenada
    while nodo is not None and nodo["next"] is not None:
        nodo = nodo["next"]
    my_list["last"] = nodo
    return my_list
    
def shell_sort(my_list, sort_crit):
    arreglo = []
    nodo = my_list["first"]
    while nodo != None:
        arreglo.append(nodo["info"])
        nodo = nodo["next"]
    n = len(arreglo)
    h = 1
    while h < n//3:
        h = 3*h + 1
    while h >= 1:
        for i in range(h, n):
            j = i
            while j >= h and sort_crit(arreglo[j], arreglo[j-h]):
                previo = arreglo[j]
                arreglo[j] = arreglo[j-h]
                arreglo[j-h] = previo
                j = j - h
        h = h // 3
    nodo = my_list["first"]
    i = 0
    while nodo != None:
        nodo["info"] = arreglo[i]
        nodo = nodo["next"]
        i += 1
    return my_list

def merge_sort (my_list, sort_crit):
    if my_list['first'] is None or my_list['first']['next'] is None:
        return my_list
    mitad = size(my_list)//2
    actual = my_list['first']
    cant = 1
    while cant < mitad:
        actual = actual ['next']
        cant +=1
    mitad_dos = actual['next']
    actual["next"] = None
    izquierda = new_list()
    derecha = new_list()
    izquierda["first"] = my_list["first"]
    derecha["first"] = mitad_dos
    izquierda["size"] = mitad
    derecha["size"] = size(my_list) - mitad
    izquierda = merge_sort(izquierda, sort_crit)
    derecha = merge_sort(derecha, sort_crit)
    resultado = new_list()
    nodo_izq = izquierda["first"]
    nodo_der = derecha["first"]
    while nodo_izq is not None and nodo_der is not None:
        if sort_crit(nodo_izq["info"], nodo_der["info"]):
            add_last(resultado, nodo_izq["info"])
            nodo_izq = nodo_izq["next"]
        else:
            add_last(resultado, nodo_der["info"])
            nodo_der = nodo_der["next"]
    while nodo_izq is not None:
        add_last(resultado, nodo_izq["info"])
        nodo_izq = nodo_izq["next"]
    while nodo_der is not None:
        add_last(resultado, nodo_der["info"])
        nodo_der = nodo_der["next"]
    return resultado

def quick_sort(my_list, sort_crit):
    if my_list["size"] <=1:
        return my_list

    indias =my_list["first"]
    menores =new_list()
    mayores = new_list()
    nodo = indias["next"]
    
    while nodo is not None:
        if sort_crit(nodo["info"], indias["info"]):  
            add_last(menores, nodo["info"])  
        else:
            add_last(mayores, nodo["info"])  
        nodo = nodo["next"]

    
    menores =quick_sort(menores,sort_crit)
    mayores = quick_sort(mayores,sort_crit)
    resultado =new_list()
    nodo =menores["first"]
    
    while nodo is not None:
        add_last(resultado,nodo["info"])
        nodo= nodo["next"]

    
    add_last(resultado,indias["info"])


    nodo =mayores["first"]
    while nodo is not None:
        add_last(resultado,nodo["info"])
        nodo= nodo["next"]

    return resultado