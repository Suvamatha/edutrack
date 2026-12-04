import operator

OPERATOR = {
    "+": operator.add,
    "-": operator.sub,
    "/":operator.truediv,
    "*": operator.mul,
    "**":operator.pow,
    "%":operator.mod
}

def compute(num1,op,num2):
    if op not in OPERATOR:
        raise ValueError("Invalid Operator")
    
    if op in ("%","/") and num2 == 0:
        raise ValueError("can't be divided by zero")
    
    if op == "**" and num1 ==0 and num2 < 0:
        raise ValueError("can't be negative power")

    return OPERATOR[op](num1, num2)

def main():
    while True:
        choice = input("Enter the calculation for eg(8 + 2) or e to exit").strip().lower()
        if choice == "e":
            print("Good Bye")
            break
        else:
            parts = choice.split()
            if(len(parts) != 3):
                print("Invalid input. use format 9 + 2")
                continue

            try:      
                num1 = float(parts[0])
                op = parts[1]
                num2 = float(parts[2])

                result = compute(num1, op, num2)
                print("Result:", result)
            
            except ValueError as error:
                print("error",error)

            except ZeroDivisionError:
                print("Error: can't divided by zero")

main()


