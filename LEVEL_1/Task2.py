# Define a function to Convert temperature
def temp_convert() :
    # Ask the user to enter a temperature value
    temp = float(input("Enter a Number: "))

    print("Enter the unit (C for Celsius & F for Fahrenheit)")
    # Ask the user to enter the unit (C or F)
    unit = input("Enter your unit : ")

    # Check If user entered Celsius 'C'
    if unit.upper() == "C" :
        # Converts celsius to fahrenheit
        fahrenheit = (temp * (9/5)) + 32 
        print(f"Temperature in fahrenheit: {fahrenheit}°F")

    # Check If user entered Fahrenheit 'F'
    elif unit.upper() == "F":
        # Convert fahrenheit to celsius
        celsius = (temp - 32) * 5/9
        print(f"Temperature in Celsius: {celsius}°C")
    # If the user entered something other than C or F
    else :
        print("You Entered Wrong unit Please Check It.")

# Call the function
temp_convert()