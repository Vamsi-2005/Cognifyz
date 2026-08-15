# Define a function Reserve a given string
def reverse_string(input_string) :
    # Reserved String Using String Slicing
    reverse_string = input_string[::-1]
    return reverse_string # (or) return input_string[::-1]

# Taking input from the user
string = input("Enter a String: ")
# Call the function
reversed = reverse_string(string)

# Print the Original string & Reserved string
print(f"The Original String is: {string} \nThe Reversed String is: {reversed}")

