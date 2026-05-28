import random

rock = ('''
    _______
---'    ____)
      (_____)
  0   (_____)
      (____)
---.__(___)
'''
)
Paper = ('''
     _______
---'    ____)____
           ______)
           ______)
 1        _______)
         _______)
---.___________)
''')
scissor =('''
    _______
---'   ____)____
          ______)
  2   __________)
      (____)
---.__(___)
''')


game_images = [rock ,Paper,scissor] 
user_choice = int(input("enter your choice 0.rock ,1.paper ,2.scissor :" ))
computer_choice = random.randint(0,2)
if user_choice >2:
        print("invalid choice")
else :
    print(game_images[user_choice])
    print(game_images[computer_choice])
    if user_choice == computer_choice :
        print("It's a draw")
    elif user_choice==0 and computer_choice==2:
        print("You won")
    elif user_choice==2 and computer_choice==0:
        print("You lose")
    elif user_choice > computer_choice:
        print("You won")
    elif user_choice< computer_choice:
        print("You lose")

