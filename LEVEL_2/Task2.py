# To guess a number between the user wants
import random

while True :

    try :
        start = int(input('Enter Start of the range: '))
        end = int(input("Enter End of the range: "))

        if start >= end :
            print("Start should be less than end.")
        
        else:
            break
    except ValueError :
        print("❌ Please Enter Valid numbers only for Range.")

# Generate secret number
secret_num = random.randint(start,end)

attempt = 0

print(f"I have selected these numbers between {start} & {end}")

while True :

    try :
        # Ask user a guess number
        guess_num = int(input("Enter a number: "))

        # Count the guess numbers
        attempt += 1

        if guess_num < secret_num :
            print("Too low! Try again.")
        elif guess_num > secret_num :
            print("Too high! Try again.")
        else :
            # Guess is correct
            print(f"🎉 congraulations You got it in {attempt} attempts.")
            break # Exit loop

    except ValueError :
        # If user text type
        print("❌ Invalid Input! Please enter numbers only.")
