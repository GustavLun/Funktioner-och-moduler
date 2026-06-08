import numbers
from operator import add
from traceback import print_tb


def string_modifier(string):
    print(string,"är en fena på programmering")

def eko(string, x):
    for i in range(x):
        print(string)

def function(x):
    end = x
    y = 1
    for i in range(1, 100):
        y *= 2
        if i <= end :
            print(y)

def last (list):
    if len (list) <2:
        print("Finns bara ett eller färre element i listan")
        return None
    return list[-1]

def cut_edges(element):
    if len(element) < 3:
        print(" för få nummer för att ta bort min och max")
        return []
    new_list = element.copy()

    new_list.remove(min(new_list))
    new_list.remove(max(new_list))

    print(new_list)
    return new_list

def increase(x):
    x += 1
    return x

def average(x,y):
    return (x + y) / 2

def list_enhancer (lista):
    if lista == []:
        print(" Listan är tom ")
    elif len(lista) > 0:
        print(f"Listan innehåller totalt {len(lista)} värden ")
        for i in range(len(lista)):
            print(f"{i+1}. {lista[i]}")

#push