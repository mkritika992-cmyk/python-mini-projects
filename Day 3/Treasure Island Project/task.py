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
print("Your mission is to find the treasure,Start the Game")
Choice_1 = input("Choose left,Right,Straight")
if Choice_1 == "Straight":
    print("Here's a big depth.Wait for ropeway or try a jump")
    Choice_2 = input("Ropeway or Jump")
    if Choice_2 == "Ropeway":
        print("You are riverside,swim or wait for the boat")
        Choice_3 = input("Swim or wait for a Boat")
        if Choice_3 == "Swim":
            print("You reached destiny,Choose any one of the 2 doors")
            choice_4 = input("Choose door 1 or 2")
            if choice_4 == "1":
                print("You got the treasure, you win")
            else:
                print("Sorry this door is empty, you lost")
        else:
            print("Boat is stuck in Ocean waves")
    else:
        print("You jumped,you fell down in depth")
else:
    print("You chose the wrong path,Game over!")




