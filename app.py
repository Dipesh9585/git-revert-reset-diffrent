
# Python Calculator using Functions

# Addition Function
def addition(a, b):
    return a + b


# Subtraction Function
def subtraction(a, b):
    return a - b


# Multiplication Function
def multiplication(a, b):
    return a * b


# Division Function
def division(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


# Modulus Function
def modulus(a, b):
    if b == 0:
        return "Error: Cannot calculate modulus by zero"
    return a % b


# Exponentiation Function
def exponentiation(a, b):
    return a ** b


# Main Function
def main():

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("*"*40)
    print("\nSelect Mathematical Operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Exponentiation (**)")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        result = addition(num1, num2)

    elif choice == "2":
        result = subtraction(num1, num2)

    elif choice == "3":
        result = multiplication(num1, num2)

    elif choice == "4":
        result = division(num1, num2)

    elif choice == "5":
        result = modulus(num1, num2)

    elif choice == "6":
        result = exponentiation(num1, num2)

    else:
        result = "Invalid choice!"

    print("\nResult:", result)


if __name__ == "__main__":
    main()

