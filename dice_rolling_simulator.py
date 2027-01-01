import random
while True:
    user_input = input("roll a die (y/n): ").lower().strip()
    if user_input == 'y':
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print(f"You rolled a ({dice1},{dice2})!")
    elif user_input == 'n':
        print("Thanks for playing!")
        break
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
