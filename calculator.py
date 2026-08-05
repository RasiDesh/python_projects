# A simple calculator 

# Addition
def add(x, y):
    sum = x + y
    return sum

# Subtraction
def sub(x, y):
    if x > y:
        diff = x - y
    else:
        diff = y - x
    return diff

# Multiplication
def mul(x, y):
    product = x * y
    return product

# Division
def div(x, y):
    if y == 0:
        return "Error: Division by zero"
    else:
        quotient = x / y
        return quotient
    
# Modulus
def mod(x, y):
    if y == 0:
        return "Error: Division by zero"
    else:
        r = x % y
        return r

# Menu
print("Select operation:")
print("1. Add")
print("2. Subtract")    
print("3. Multiply")
print("4. Divide")
print("5. Modulus")

# Script execution
if __name__ == "__main__":
    choice = input("Enter choice (1/2/3/4/5/0): ")

    if choice == '0':
        print("Exiting the calculator.")
    else:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print(num1, "+", num2, "=", add(num1, num2))
        elif choice == '2':
            print(num1, "-", num2, "=", sub(num1, num2))
        elif choice == '3':
            print(num1, "*", num2, "=", mul(num1, num2))
        elif choice == '4':
            print(num1, "/", num2, "=", div(num1, num2))
        elif choice == '5':
            print(num1, "%", num2, "=", mod(num1, num2))
        else:
            print("Invalid input")
