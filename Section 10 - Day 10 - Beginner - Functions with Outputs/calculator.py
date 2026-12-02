from art import logo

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
    "/": divide
}

print(logo)
first_operand = float(input("Enter first operand: "))
second_operand = float(input("Enter second operand: "))
operation = input("Pick an operation [+, -, *, /]: ")


if operation in operations:
    result = operations[operation](first_operand, second_operand)
    print(f"Result: {result}")
else:
    print("Invalid operation")





