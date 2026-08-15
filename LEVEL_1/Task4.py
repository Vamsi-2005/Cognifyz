# Basic Calculator 
print("🔢Basic Calculator🔢")

# Infinite loop  allow repeated calculations until user exit
while True :
    try:
        # Ask the user enter two numbers
        num1 = int(input("Enter the first number: "))
        num2 = int(input("Enter the second number: "))
        
        # Display the available operations to the user
        print("\nChoose an operation:")
        print(" +  for Addition")
        print(" -  for Subtraction")
        print(" *  for Multiplication")
        print(" /  for Division")
        print(" %  for Modulus")
        print(" exit to quit")

        operator = input("Enter Operator: ")

        # Check if the user wants to exit the calculator
        if operator.lower() == "exit" :
            print("Exit Successfully. Thank You!")
            break # Exit the loop
        
        # persorm the operator based on user's input
        if operator == "+" :
            result = num1+num2
        elif operator == "-" :
            result = num1-num2
        elif operator == "*" :
            result = num1*num2
        elif operator == "/" :
            if num2==0 :
                result = "Error: Cannot divide by zero"
            else :
                result = num1/num2
        elif operator == "%" :
            result = num1 % num2
        else :
            result = "Invalid!" # Invalid Operator input
        
        # Display the result to the user
        print(f"{num1} {operator} {num2} = {result}")


    except ValueError:
        print("❌ Please Enter valid numbers only.")                

