import random

secret_number = random.randint(1, 10)
attempts = 5

print("Welcome to the Number Guesser Game!")
print("I have selected a number between 1 and 10. Can you guess it?")       
while attempts > 0:
    guess = int(input("Enter your guess: "))
    
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the number!")
        break
    
    attempts -= 1
    print(f"You have {attempts} attempts left.")