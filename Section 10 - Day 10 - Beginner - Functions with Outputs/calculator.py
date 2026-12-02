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

def calculator():

    should_continue = True
    print(logo)
    first_operand = float(input("Enter first operand: "))
    result = 0
    while should_continue:
        second_operand = float(input("Enter next operand: "))
        operation = input("Pick an operation [+, -, *, /]: ")

        if operation in operations:
            result = operations[operation](first_operand, second_operand)
            print(f"Result: {result}")
        else:
            print("Invalid operation")

        choice = input("Do you want to continue with previous result? (yes/no): ").lower()

        if choice == "yes":
            first_operand = result
        elif choice == "no":
            should_continue = False
            exit_choice = input("Do you want to start a new calculation? (yes/no): ").lower()
            if exit_choice == "yes":
                print("\n"*200)
                calculator()
            else:
                print("Calculator stopped. Goodbye!")
            
        

calculator()





