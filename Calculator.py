import art_calculator

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def display_operations():
    for key in operations:
        print(key)

print(art.logo)

number = int(input("What's the first number?: "))
display_operations()
operation = str(input("Pick an operation: "))
next_num = int(input("What's the next number?: "))

result = operations[operation](number, next_num)

print(f"{number} {operation} {next_num} = {result}")
option = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ").lower()

while True:
    if option == "n":
        print("\n" * 50)
        print(art.logo)
        number = int(input("What's the first number?: "))
        display_operations()
        operation = input("Pick an operation: ")
        next_num = int(input("What's the next number?: "))

        result = operations[operation](number, next_num)

        print(f"{number} {operation} {next_num} = {result}")
        option = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ").lower()
    else:
        number = result
        display_operations()
        operation = input("Pick an operation: ")
        next_num = int(input("What's the next number?: "))

        result = operations[operation](number, next_num)

        print(f"{number} {operation} {next_num} = {result}")

        option = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ").lower()
