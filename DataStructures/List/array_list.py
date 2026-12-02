def new_list():
    newlist = {
        'elements': [],
        'size': 0,
    }
    return newlist

def get_element(my_list, index):
    return my_list["elements"][index]

def is_present(my_list, element, cmp_function):
    pos = -1
    i = 0
    while i < my_list["size"] and pos == -1:
        if cmp_function(element, my_list["elements"][i]) == 0:
            pos = i
        i += 1
    return pos

def add_first(my_list,element):
	my_list["elements"].insert(0,element)
	my_list["size"] +=1
	return my_list

def add_last(my_list,element):
	my_list["elements"].append(element)
	my_list["size"] +=1
	return my_list

def size(my_list):
    if isinstance(my_list, dict) and "size" in my_list:
        return my_list["size"]
    return 0

def first_element(my_list):
	return my_list["elements"][0]

def is_empty(my_list):
    return my_list["size"] == 0

def last_element(my_list):
    return my_list["elements"][-1]

def delete_element(my_list, pos):
    if pos < 0 or pos >= my_list["size"]:
        raise IndexError("list index out of range")
    my_list["elements"].pop(pos)
    my_list["size"] -= 1
    return my_list

def remove_first(my_list):
    if is_empty(my_list):
        raise IndexError("list index out of range")
    removed = my_list["elements"].pop(0)
    my_list["size"] -= 1
    return removed

def remove_last(my_list):
    if is_empty(my_list):
        raise IndexError("list index out of range")
    removed = my_list["elements"].pop()
    my_list["size"] -= 1
    return removed

def insert_element(my_list, element, pos):
    if pos < 0 or pos > my_list["size"]:
        raise IndexError("list index out of range")
    my_list["elements"].insert(pos, element)
    my_list["size"] += 1
    return my_list

def change_info(my_list, pos, element):
    if pos < 0 or pos >= my_list["size"]:
        raise IndexError("list index out of range")
    my_list["elements"][pos] = element
    return my_list

def exchange(my_list, pos1, pos2):
    if pos1 < 0 or pos1 >= my_list["size"] or pos2 < 0 or pos2 >= my_list["size"]:
        raise IndexError("list index out of range")
    my_list["elements"][pos1], my_list["elements"][pos2] = my_list["elements"][pos2], my_list["elements"][pos1]
    return my_list

def sub_list(my_list, pos, num_elements):
    if pos < 0 or pos >= my_list["size"] or (pos + num_elements) > my_list["size"]:
        raise IndexError("list index out of range")
    
    sub = new_list()
    for i in range(pos, pos + num_elements):
        add_last(sub, my_list["elements"][i])
    return sub 

def default_sort_criteria(element_1, element_2):
   is_sorted = False
   if element_1 < element_2:
      is_sorted = True
   return is_sorted

def insertion_sort(my_list, sort_crit=default_sort_criteria):
    n = my_list['size']
    for i in range(1,n):
        j = i
        while (j >=1) and sort_crit(get_element(my_list, j), get_element(my_list, j-1)):
            exchange (my_list, j, j-1)
            j -= 1   
    return my_list

def selection_sort(my_list, sort_crit=default_sort_criteria):
    n=my_list['size']
    for i in range(n-1):
        min_pos=i
        for j in range(i+1, n):
            if sort_crit(get_element(my_list, j),
                         get_element(my_list, min_pos)):
                min_pos=j
        if min_pos != i:
            exchange(my_list, i, min_pos)
    return my_list

def shell_sort(my_list, sort_crit=default_sort_criteria):
    n=my_list['size']
    gap=n//2
    while gap>0:
        for i in range(gap, n):
            j=i
            while (j>=gap) and sort_crit(get_element(my_list, j),get_element(my_list, j-gap)):
                exchange(my_list, j, j-gap)
                j-=gap
        gap//=2
    return my_list

def merge_sort(my_list, sort_crit=default_sort_criteria):
    if my_list['size'] > 1:
        mid = my_list['size'] // 2
        izq = sub_list(my_list, 0, mid)
        der = sub_list(my_list, mid, my_list['size'] - mid)
        merge_sort(izq, sort_crit)
        merge_sort(der, sort_crit)
        i = j = k = 0
        while i < izq['size'] and j < der['size']:
            if sort_crit(get_element(izq, i), get_element(der, j)):
                change_info(my_list, k, get_element(izq, i))
                i += 1
            else:
                change_info(my_list, k, get_element(der, j))
                j += 1
            k += 1
        while i < izq['size']:
            change_info(my_list, k, get_element(izq, i))
            i += 1
            k += 1
        while j < der['size']:
            change_info(my_list, k, get_element(der, j))
            j += 1
            k += 1
    return my_list

def quick_sort(my_list, sort_crit):
    tamaño = size(my_list)
    if tamaño <= 1:
        return my_list

    indias = get_element(my_list, 0)
    menores = new_list()
    mayores = new_list()

    for n in range(1, tamaño):
        elem = get_element(my_list, n)
        if sort_crit(elem, indias):
            add_last(menores, elem)
        else:
            add_last(mayores, elem)

    menores = quick_sort(menores, sort_crit)
    mayores = quick_sort(mayores, sort_crit)
    resultado = new_list()
    for i in range(size(menores)):
        add_last(resultado, get_element(menores, i))
    add_last(resultado, indias)
    for i in range(size(mayores)):
        add_last(resultado, get_element(mayores, i))
    return resultado