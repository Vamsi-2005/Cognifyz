# Password Strength Checker
import string

# Define the function to check password strength
def password_checker(password):

    length = len(password) >= 8
    upper = any(char.isupper() for char in password)
    lower = any(char.islower() for char in password)
    digit = any(char.isdigit() for char in password)
    special = any(char in string.punctuation for char in password)

    count = sum([length, upper, lower, digit, special])

    if count == "5" :
        print("Excellent password! ✅")
    elif count == "4" :
        print("Medium password! ⚠️")
    else :
        print("Week password! ❌")

    # If not strong password give suggestions.
    if count < 5 :
        if not length :
            print("Minimum 8 characters.")
        if not upper :
            print("Add atleast one UPPER CASE letter.")
        if not lower :
            print("Add atleast one lowercase letter.")
        if not digit :
            print("Add atleast one number [0-9].")
        if not special :
            print("Add atleast one special character [!, @, #, etc.]")
            

# Ask user input
user_input = input("Enter your password: ")
password_checker(user_input)

