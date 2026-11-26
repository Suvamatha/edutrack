import operator

HISTORY_FILE = "history.txt"

OPERATOR = {
    "+":operator.add,
    "-":operator.sub,
    "*": operator.mul,
    "/": operator.truediv
}

class CalculateError(Exception):
    pass

def clean(number):
    if number.is_integer():
        return int(number)
    return number

def save_history(equation):
    # file = file.open(HISTORY_FILE,"a")
    with open(HISTORY_FILE,"a")as file:
        file.write(equation + "\n")

def show_history():
    try: 
        with open(HISTORY_FILE,"r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("There is nothing to show")
        return

    if not lines:
        print("There is nothing to show")
        return
    
    for line in reversed(lines):
        print(line.strip())

def clear_history():
    with open(HISTORY_FILE,"w") as file:
        pass
    print("History cleared!!")

def compute(num1, op, num2):
    if op not in OPERATOR:
        raise CalculateError("Invalid Operator")
    if op == "/" and num2 == 0:
        raise CalculateError("Can't be divided by zero")
    return OPERATOR[op](num1, num2)

def main():
    while True:
        text = input(
            "\nEnter calculation (example: 8 + 2) or commands:\n"
            "History (h)\n"
            "Clear (c)\n"
            "Exit (e)\n"
            "Enter your choice: ").strip()
        choice = text.lower()

        if choice == "e":
            print("Good Bye")
            break

        elif choice == "h":
            show_history()
        
        elif choice == "c":
            clear_history()
        
        else:
            parts = text.split()
            try:
                if len(parts)!=3:
                    raise CalculateError("Invalid input. use format: 8 + 2")

                num1 = float(parts[0])
                op = parts [1]
                num2 = float(parts [2])

                result = clean(compute(num1,op, num2))

                equation = f"{clean(num1)} {op} {clean(num2)} = {result}"

                print("Result:", result)
                save_history(equation)

            except CalculateError as error:
                print(error)
            except ValueError:
                print("please enter valid numbers")

main()