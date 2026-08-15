
# To guess a random num between 1 to 100
import random

# Generate secret number
secret_num = random.randint(1,10)

attempt = 0

# Repeat until guess is correct
while True :
    try :
        # Ask user a guess number
        guess_num = int(input("Guess a Number between 1 to 100: "))

        # Count the guess numbers
        attempt +=1

        if guess_num < secret_num :
            print("Too low! Try again.")
        elif guess_num > secret_num :
            print("Too high! Try again.")
        else :
            # Guess is correct
            print(f"🎉 congraulations You got it in {attempt} attempts.")
            break # Exit loop
    
    except ValueError:
        # If user text type
        print("❌ Invalid Input! Please enter numbers only.")
