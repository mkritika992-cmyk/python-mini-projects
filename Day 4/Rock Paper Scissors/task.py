import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_images = [rock , paper , scissors]

users_choice = int(input("Enter number 0 for Rock , 1 for Scissors , 2 for paper"))
if users_choice >= 0 and users_choice <= 3:
    print(f"YOU Choose: {users_choice}")
    print(game_images[users_choice])
computer_choice = random.randint(0,2)
print(f"computer choose: {computer_choice}")
print(game_images[computer_choice])
if users_choice >= 3 or users_choice < 0:
    print("You typed an invalid option")
elif users_choice == 0 and computer_choice ==  2:
    print("You loose")
elif users_choice == 0 and computer_choice == 1:
    print("You win")
elif computer_choice == 2 and users_choice == 1:
    print("You win")
elif computer_choice == 1 and users_choice == 2:
    print("You loose")
elif computer_choice == 0 and users_choice == 1:
    print("You loose")
elif users_choice == 2 and computer_choice == 0:
    print("You win")
elif computer_choice == users_choice:
    print("This is a draw")


