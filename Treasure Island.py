print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
road = input('''You're at a cross road. Where do you want to go?

        Type "left" or "right"\n''')
if road.lower() == "left":
    water = input('''You've come to a lake. There is an  island in the middle of the lake.

        Type "wait" to wait for a boat. Type "swim" to swim across.\n''')
    if water.lower() == "wait":
        island = input('''You arrive at the island unharmed. There is a house with 3 doors.
  One red, one yellow and one blue. Which colour do you choose?\n''')
        if island.lower() == "red":
            print("You were burned by the goblet of fire! Red is never a good color!")
        elif island.lower() == "blue":
            print("You were eaten by a hungry beast. I'm sorry, you tried")
        elif island.lower() == "yellow":
            print("Whoa! You Win!")
        else:
            print("You Goat! You can't follow simple instruction! You didn't die sha")
    elif water.lower() == "swim":
        print("Yikes! Why would you decide to swim, now you've been eaten by a Crocodile!")
    else:
        print("Nama! You can't follow simple instruction! You didn't die sha")
elif road.lower() == "right":
    print("Oh No! Your pick led you straight to hell")
else:
    print("You Donkey! You can't follow simple instruction! You didn't die sha")