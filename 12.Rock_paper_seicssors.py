
import random
rock = ''' '''
paper = ''' '''
sciessors = ''' '''

game_images = [rock,paper,sciessors]
user_choice = int(input("what do yu choose ? Type 0 for rock, 1 for paper or 2 for sciessors.\n"))

if user_choice >= 3 or user_choice <0 :
    print("you typed an invalid number, you loose ")
else :
    print(game_images[user_choice])
    computer_choice = random.randint(0,2)
    print("computer choice : ")
    print(game_images[computer_choice])

    if user_choice == 0 and computer_choice == 2 :
        print("you win !")
    elif computer_choice == 0 and user_choice == 2 :
        print("you loose ")
    elif computer_choice > user_choice:
        print("you loose")
    elif user_choice > computer_choice :
        print("you win")
    elif computer_choice == user_choice :
        print("it's a draw ")

