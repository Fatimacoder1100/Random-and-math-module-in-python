import random
play = True
number = str(random.randint(10,20))

print("I will generate a number from 10 to 20, and you have to guess the number one digit at a time.")
print("The game ends when you get 1 hero!")

while play:
    guess = int(input("Give me your best guess."))
    if number == guess:
        print("You win the game.")
        print("The number is" , number)
        break
    else:
        print("That's quite wrong!")