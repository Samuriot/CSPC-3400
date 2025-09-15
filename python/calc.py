# Jomikael Ruiz
# CPSC 3400 Participation
# 2/5/25

# used to store the result of the last operation
memory = 0

# addition
def add(x, y):
    global memory
    result = x + y
    memory = result
    return result

# subtraction
def sub(x, y):
    global memory
    result = x - y
    memory = result
    return result

# multiplication
def mul(x, y):
    global memory
    result = x * y
    memory = result
    return result

#division
def div(x, y):
    global memory
    result = x / y
    memory = result
    return result

# modulo operator
def mod(x, y):
    global memory
    result = x % y
    memory = result
    return result

if __name__ == "__main__":
    userin = input("Provide Operation: ").upper()
    while(userin != "STOP" and userin != "QUIT" and userin != "EXIT"):
        # takes in user input and parses data in format: number operator number
        # e.g., 2 + 2
        expression = userin.split()
        operator = expression[1]
        numIns = len(expression)
        operand1 = float(expression[0])
        operand2 = float(expression[2])
        result = 0
        if operator == '+':
            result = add(operand1, operand2)
        elif operator == '-':
            result = sub(operand1, operand2)
        elif operator == '*':
            result = mul(operand1, operand2)
        elif operator == '/':
            result = div(operand1, operand2)
        elif operator == '%':
            result = mod(operand1, operand2)
        else:
            result = "ERROR"
            print("Invalid Operator")

        # prints out the result of calculation in float format
        if result != "ERROR":
            print("{0} {1} {2} = {3}".format(operand1, operator, operand2, result))
        userin = input("Provide Operation: ").upper()

