memory = 0

def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mult(x, y):
    return x * y

def div(x, y):
    return x / y

def calc(op, x, y=None):
    global memory
    result = 0
    if x == None and y != None:
        x = memory
        
    if y != None:
        result = op(x,y)
        
    else:
        result = op(x)
        
    memory = result
    return result

def printResult(result, op, x, y=None):
    if result == "ERROR":
        return
    elif y != None:
        print("{0} {1} {2} = {3}".format(x, op, y, result))
    else:
        print(f"{x} {op} = {result}")

if __name__ == "__main__":
    userin = input("Provide Expression: ").upper()
    while(userin != "STOP" and userin != "EXIT" and userin != "QUIT"):
        expression = userin.split()
        numInputs = len(expression)
        if numInputs == 0:
            print("Invalid Number of Terms")
            userin = input("Provide Expression: ").upper()
            continue
        op = expression[0]
        x = None
        y = None
        if numInputs == 1:
            x = memory
        elif numInputs == 2:
            x = memory
            y = float(expression[1])
        elif numInputs == 3:
            x = float(expression[1])
            y = float(expression[2])
            
        if op == "+":
            result = calc(add, x, y)
        elif op == "-":
            result = calc(sub, x, y)
        elif op == "*":
            result = calc(mult, x, y)
        elif op == "/":
            result = calc(div, x, y)
        else: 
            print("Invalid Operation: ")
        
        printResult(result, op, x, y)
        userin = input("Provide Expression: ").upper()