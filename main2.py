import random
options = ["Rock", "Paper", "Scissors"]
user_choice = input("Enter your choice : ")
computer_choice = random.choice(options)

print("The user's choice is " , user_choice)
print("The computer's choice is " , computer_choice)

if user_choice == computer_choice:
    print("It's a tie.")
elif user_choice == "rock" and computer_choice == "scissors":
    print("Rock smashes the scissors.You won!")
elif user_choice == "paper" and computer_choice == "rock":
    print("Paper cover's the rock.You won!")
elif user_choice == "scissors" and computer_choice == "paper":
    print("Scissors cut the paper.You won!")
else:
    print("You lose!")