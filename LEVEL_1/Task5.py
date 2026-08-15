# Def a function to check if the given text is a palindrome or not.
def is_palindrome(text) :
    # Convert the input text to lowercase
    text = text.lower()
    
    # Reserved the text using slicing
    reversed_text = text[::-1]
    # Check if the original and reserved text are the same
    if text == reversed_text :
        print("It is a Palindrome !!")
    else : 
        print("It is Not a palindrome !!")

# Take input from the user
string = input("Enter a String: ")
# Call the function
is_palindrome(string)


