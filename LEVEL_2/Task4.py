# Function Generate Fibonacci sequence up to n terms
def generate_fibonacci(n) :
    if n <= 0 :
        print("Please enter a positive integer.")
    elif n == 1:
        print("Fibonacci sequence up to 1 term: ")
        print("0")
    elif n == 2:
        print(f"Fibonacci sequence up to 2 terms: ")
        print("0, 1")
    else :
        print(f"Fibonacci sequence up to {n} terms: ")
        first = 0
        second = 1
        print(first, end=", ")
        print(second, end=", ")


        for i in range (2, n):
            next_term = first + second
            print(next_term, end=", " if i<n-1 else "\n")
            # update previous terms
            first = second
            second = next_term

try:
    # Get User input
    user = int(input("Enter the number of terms: "))
    generate_fibonacci(user)  # Call the function
except ValueError:
    print("❌ Please enter a valid number(integers only).")

