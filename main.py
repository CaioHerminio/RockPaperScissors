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

images = [rock, paper, scissors]


player_choice = int(input("Choose your move. Type 0 for rock, 1 for paper, or 2 for scissors.\n"))

import random
computer_choice = random.randint(0, 2)

print("The computer chose:")
print(images[computer_choice])

if player_choice < 0 or player_choice >= 3:
  print("INVALID NUMBER, YOU LOSE!")
elif player_choice == 0 and computer_choice == 2:
  print("YOU WIN")
elif player_choice == 2 and computer_choice == 0:
  print("YOU LOSE")
elif player_choice > computer_choice:
  print("YOU WIN")
elif player_choice < computer_choice:
  print("YOU LOSE")
elif player_choice == computer_choice:
  print("TIE")
