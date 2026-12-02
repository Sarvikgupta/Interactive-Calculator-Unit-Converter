
# Project 01: Interactive Calculator & Unit Converter

# Conversion factors
conversion_factors = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Read a valid number from the user
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Addition function
def add(a, b):
    return a + b


# Subtraction function
def subtract(a, b):
    return a - b


# Multiplication function
def multiply(a, b):
    return a * b


# Division function
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Kilometres to miles conversion
def km_to_miles(km):
    return km * conversion_factors["km_to_miles"]


# Celsius to Fahrenheit conversion
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Kilograms to pounds conversion
def kg_to_pounds(kg):
    return kg * conversion_factors["kg_to_pounds"]


# Unit converter menu
def unit_converter():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            km = read_number("Enter the distance in kilometres: ")
            print("Distance in miles:", km_to_miles(km))

        elif choice == "2":
            celsius = read_number("Enter the temperature in Celsius: ")
            print("Temperature in Fahrenheit:",
                  celsius_to_fahrenheit(celsius))

        elif choice == "3":
            kg = read_number("Enter the weight in kilograms: ")
            print("Weight in pounds:", kg_to_pounds(kg))

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


# Main calculator menu
def main():
    while True:
        print("\n===== Interactive Calculator & Unit Converter =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Convert Units")
        print("6. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("Thank you for using the program. Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):
            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(num1, num2))

            elif choice == "2":
                print("Result:", subtract(num1, num2))

            elif choice == "3":
                print("Result:", multiply(num1, num2))

            elif choice == "4":
                print("Result:", divide(num1, num2))

        elif choice == "5":
            unit_converter()

        else:
            print("Invalid choice! Please pick a number from 1 to 6.")


# Run the program
if __name__ == "__main__":
    main()