'''
PROJEKT2.PY: En lista där det går att lägga till ändra och ta bort innehåll!

__author__  = "Sion Berg"
__version__ = "1.0.0"
__email__   = "sion.berg@elev.ga.dbgy.se"
'''

import os
from colors import bcolors

# visar lista
burgers = [  "Cheeseburger","Chickenburger", "Big Mac", "Smashed Burger",]

# visar listan
def show_list():    
    print(f"{bcolors.YELLOW}Hamburgare")
    for i in range(len(burgers)):
        print(f"{i+1} , {burgers[i]}")
        print(f"-----------------------")

# för att kunna lägga till till listan
def add_to_list():
    name = input(f"{bcolors.BLUE}Vilken burgare vill du lägga till ?: ")
    burgers.append(name)
    print(f"{bcolors.YELLOW} {name} Tillagd!")

# för att få möjligheten till att ändra i listan
def change_burger():
    choice = input(f"{bcolors.BLUE}Vilken plats vill du ändra: ")
    try:
        index = int(choice) -1
        if 0 <= index < len(burgers):
            index = int(choice) -1
            old = burgers[index]
            new = input(f"{bcolors.BLUE}Vad ska den bytas till?: ")
            burgers[index] = new
            print(f"{bcolors.YELLOW} {old} ändrades till {new}!")
        else:
            print(f"{bcolors.BLUE}Kom ihåg att skriv en siffra som motsvarar en burgare i listan")
    except: 
        print(f"{bcolors.BLUE}kom ihåg att skriva en siffra som motsvarar en burgare i listan!")

# använder .pop för att kunna ta bort från listan
def remove_burger():
    choice1 = input(f"{bcolors.BLUE} Vilken plats vill du ta bort?: ")
    try:
        index = int(choice1) -1
        if 0 <= index < len(burgers):
         removed = burgers.pop(index)
         print(f"{removed} togs bort!")
        else:
            print(f"{bcolors.BLUE}kom ihåg att skriva en siffra som motsvarar en burgare i listan!")
    except:
        print(f"{bcolors.BLUE}kom ihåg att skriva en siffra som motsvarar en burgare i listan!")

# självaste programmet
while True:
    show_list()  
    
    print(f"{bcolors.GREEN}1. Lägg till")
    print(f"{bcolors.GREEN}2. Ändra")
    print(f"{bcolors.GREEN}3. Ta bort")

    val = input("Vad vill du göra? (1,2,3) , Skriv 'q' för att avsluta: ")

    if val == "q":
        print(f"{bcolors.RED}Avslutar! Här är din lista")
        show_list()
        break
    elif val == "1":
        add_to_list()
    elif val == "2":
        change_burger()
    elif val == "3":
        remove_burger()
   

