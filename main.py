# def add(x, y):
#     return x + y
# result = add(1, 1)
# print(f"1+1 är {result}")
#
# result = add(12, 21)
# print(f"12 + 21 är {result}")
#
# def view_menu():
#     print("")
#     print("** Välj ett alternativ **")
#     print("1. Visa "todo-lista")
#     print("2. Lägg till ny uppgift")
#     print("3. Avsluta ")
#
# def view_todo_list():
#     if len(todo_items) == 0:
#         print("Listan är tom")
#
#
#     else:
#         for item in todo_items:
#             print(f"> {item}")
#
# def add_todo():
#     text = input("Vad vill du göra? ")
#     todo_items.append(text)
#
#
#
# todo_items = []
# is_running = True
#
# while is_running:
#     view_menu()
#     choice = input("> ")
#
#     if choice == "1":
#         view_todo_list()
#     elif choice == "2":
#          add_todo()
#     elif choice == "3":
#         is_running = False
from random import random
from shutil import move
from traceback import print_tb


# "-------------------------------------------------------------------------------------------------------------------"

#1a
#antingen kommer den printa inget eller "hej test"
def foo(x):
    print("test")
foo("tjo")
# Fel men jag förstår, foo("hej" är bara vilseledande. def foo() kan innehålla vad som helst inom parentesen, men när den kallas kommer den alltid print "test"¨'

# "-------------------------------------------------------------------------------------------------------------------"

#1b
# Den kommer printa 3 och fem eftersom funktionen ej blir kallad i printen
def fun1(x,y):
    return x*y
print(fun1(3,4))
#Så som jag skrev den nu kallar på funktionen så den funkar.

## "-------------------------------------------------------------------------------------------------------------------"

#1c
def fun1(x,y):
    return x*y
print(fun1(3,4))
# Ja så 1c var så som jag skrev om 1b.

# "-------------------------------------------------------------------------------------------------------------------"

#1d
def fun2(i):
    return 5 * i
x = 2
y = 3
a = fun2(fun2(x) + fun2(y))
print(a)
#svar blir nog 100?
#aa 5 *25 är ju 125 så aa jag hade rätt men inte på matten..

# "-------------------------------------------------------------------------------------------------------------------"

#1e
a = 5
def fun3(a):
    a += 1

a+= 2
print(a)
# Funktionen blir ej kallad, så a = 5 men plussas med 2. Printen blir då 7

# "-------------------------------------------------------------------------------------------------------------------"

#1f
def foo(i):
    return 2*i*i
def goo (x,y):
    return x(y)
a = goo(foo , 3)
print(a)
# Okej så när a printas så körs goo vilket är bara ska visa x och y men foo körs där inne, och foo tar y som 3 vilket då blir 2*3*3 vilket blir 18 och endast ett x värde.

# "-------------------------------------------------------------------------------------------------------------------"

#1g
def is_number(x):
    if isinstance (x,int) or isinstance (x,float):
        return True
    return False

print(is_number("hej"))
print(is_number(42))
# is instance innehåller x, och en int så returnar true, om den innehåller x och en float så blir det false
# Min första tanke är att den den andra Return True är onödigt och kan göras om till False direkt.
# Vi kan korta ner den till en rad genom att ta "OR för nästa elif istället.

# "-------------------------------------------------------------------------------------------------------------------"

#1h
def average_words (strings):
    found = []
    for item in strings:
        if 4 < len(item)<8:
            found.append(item)
    return found

print (average_words(["sup", "how is", "it", "going", "on", "programs", "and", "coding"]))

# koden printar inget för vi har ingen variabel eller print som skall visa något. Vi kan antingen sätta en print innan average_words i slutet eller sätta upp en ny variable och sätta tex result = average_words och printa den sen.

# "-------------------------------------------------------------------------------------------------------------------"

#1i
# Första tolkning är att den ska hitta minsta nummer, 4 specifika nummer och 100


def find_min(numbers):
    if not numbers:
        print("Inga nummer i listan")
        return None

    counter = numbers[0] # Detta sätter counter som värdet på första indexet i listan

    for item in numbers[1:]: # Vi väljer sedan att den ska börja på index 2 där den letar efter ett mindre värde
        if item < counter:# sätter jag då värdet på 10 på index [0] kommer counter direkt vara det värde och sedan leta efter ett mindre värde, hittar den ett mindre värde kommer den att byta till de nya mindre värdet.
            counter = item
    print(f"The smallest item in: {counter}")
    return counter

find_min([10, 3, -4, -11])
find_min([])
find_min([100])
#Funktionen skall printa de minsta nummret i listan, men just ju skrivs 0 ut i listor som inte ens har 0

#"-------------------------------------------------------------------------------------------------------------------"


#2 Öva på funktioner

# 1.
from main_function import string_modifier
string_modifier("Håkan")

# "-------------------------------------------------------------------------------------------------------------------"

# 2.
from main_function import eko
eko("Åke", 5)

# "-------------------------------------------------------------------------------------------------------------------"
# 3.
from main_function import function
function(5)

# "-------------------------------------------------------------------------------------------------------------------"
# 4.
from main_function import last
print(last(["Jens", "Håkan", "Kurt"]))

# "-------------------------------------------------------------------------------------------------------------------"
# 5.
from main_function import cut_edges
cut_edges([5,10,22,55,100])

# "-------------------------------------------------------------------------------------------------------------------"
# 6.
from main_function import increase
print(increase(6))

# "-------------------------------------------------------------------------------------------------------------------"
# 7.
from main_function import average
print(average(5, 5))

# "-------------------------------------------------------------------------------------------------------------------"
# 8.
from main_function import  list_enhancer
list_enhancer([5, 4, 2, 6, 11, 22])

# "-------------------------------------------------------------------------------------------------------------------"
# 3.1 Spelet 21
def find_tal():
    summa = 0
    tal = 1
    while summa <= 21:
        summa += tal
        if summa > 21:
            print(tal, " Är siffran som fick summan att gå över 21")
        tal += 1

find_tal()

# "-------------------------------------------------------------------------------------------------------------------"

# 3.2 Spelet 21
def find_tal2():
    import random
    summa = 0

    while summa <= 21:
        tal = random.randint(1, 13)
        summa += tal
        print(f"Dealern drog {tal} summan är nu {summa}")
        if summa > 21:
            print(tal, " Är siffran som fick summan att gå över 21")

# "-------------------------------------------------------------------------------------------------------------------"

# find_tal2()

# 3.3 Spelet 21
def find_tal3():
    import random
    spelare_summa = 0
    dealer_summa = 0

    while spelare_summa <=21 and dealer_summa <= 21:
        tal_spelare = random.randint(1, 10)
        tal_dealer = random.randint(1, 10)
        spelare_summa += tal_spelare
        dealer_summa += tal_dealer
        print(f"Dealern drog {tal_dealer} summan är nu {dealer_summa}")
        print(f"Du drog {tal_spelare} din summa är {spelare_summa}")
        while spelare_summa <= 21 and dealer_summa <= 21:
            choice = (input("Vill du dra ett till kort? Ja eller nej"))
            if choice == "Ja" :
                tal_spelare = random.randint(1, 10)
                tal_dealer = random.randint(1, 10)
                spelare_summa += tal_spelare
                dealer_summa += tal_dealer
                print(f"Du drog nu {tal_spelare} summan är {spelare_summa}")
            elif choice == "nej":
                tal_dealer = random.randint(1, 10)
                dealer_summa += tal_dealer
            if dealer_summa > 21:
                print(" Dealern är tjock ")
                break
            elif spelare_summa > 21:
                print(" Spelaren blev tjock ")
                break

find_tal3()

# "-------------------------------------------------------------------------------------------------------------------"

# 4.2 Pokerhand

def poker_hand():
    import random
    hand = []
    färger = ["Hjärter", "klöver" ,"Spader", "Ruter"]
    värde = random.randint(2, 14)


    for i in range (5):
        färg = random.choice(färger)
        värde = random.randint(2, 14)

        kort = [färg , värde]
        hand.append(kort)
    return hand
#
#
# # "-------------------------------------------------------------------------------------------------------------------"
#
#
# 4.2 Pokerhand
def compare_cards(hand):
    färg_count = {}
    värde_count = {}

    for kort in hand:
       färg = kort[0]

       if färg in färg_count:
           färg_count[färg] += 1
       else:
        färg_count [färg] = 1

    for kort in hand:
        värde= kort[1]

        if värde in värde_count:
            värde_count[värde] += 1
        else:
            värde_count[värde] = 1
    for värde, antal in värde_count.items():
        if antal==2:
            print(f"Par i {värde}")
        elif antal==3:
            print(f"Triss i {värde}")
        elif antal==4:
            print(f"Fyrtal i {värde}")
#
#
# "-------------------------------------------------------------------------------------------------------------------"

    for färg, antal in färg_count.items():
        print(f"Du har {antal} st {färg}")
#
#
#
# 4.3 Pokerhand
hand = poker_hand()
compare_cards(hand)

# "-------------------------------------------------------------------------------------------------------------------"

#  5 Turtle graphics
import turtle as t
def square(x):
    sido_längd = x
    import turtle as t
    for x in range(4):
        t.forward(sido_längd)
        t.left(90)

    return sido_längd

def distance_new_square(distans):
    import turtle as t
    t.penup()
    t.forward(distans)
    t.pendown()

def rita_squares(sido_längd, distans, count):

    for _ in range (count):
        square(sido_längd)
        distance_new_square(distans)




rita_squares(50,100,1,)

def draw_circle(steps,length, int=20):
    for _ in range (steps):
        t.forward(length)
        t.left(int)

draw_circle(20,30)



