
HISTORY_FILE = "history.txt"


def show_history():
    try:
        with open(HISTORY_FILE, 'r') as file:
            lines = file.readlines()

        if not lines:
            print("There is nothing to show")
        else:
            for line in reversed(lines):
                print(line.strip())

    except FileNotFoundError:
        print("There is nothing to show")


def clear_history():
    with open(HISTORY_FILE, "w") as file:
        pass

    print("History cleared!!")


def save_history(equation, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(equation + " = " + str(result) + "\n")


def calculate(user_input):
    user_input = user_input.replace("+", " + ")
    if not user_input.startswith("-"):
        user_input = user_input.replace("-"," - ")
        
    user_input = user_input.replace("*", " * ")
    user_input = user_input.replace("/", " / ")
    parts = user_input.split()

    if len(parts) != 3:
        print("Invalid input. Use format: 8 + 8")
        return

    try:
        num1 = float(parts[0])
        op = parts[1]
        num2 = float(parts[2])
    except ValueError:
        print("Please enter valid numbers")
        return

    if op == '+':
        result = num1 + num2
    
    elif op == '-':
        result = num1 - num2
        

    elif op == '*':
        result = num1 * num2


    elif op == '/':
        if num2 == 0:
            print("Can't divide by 0")
            return
        result = num1 / num2

    else:
        print("Invalid operator, use only (+, -, /, *)")
        return

    if result.is_integer():
        result = int(result)

    print("Result:", result)
    save_history(user_input, result)


def main():
    print("--- Simple Calculator ---")

    while True:
        user_input = input(
            "\nCalculate (+, -, *, /) or commands:\n"
            "History (h)\n"
            "Clear (c)\n"
            "Exit (e)\n"
            "Enter your choice: "
        ).strip()

        if user_input.lower() == "c":
            clear_history()

        elif user_input.lower() == "e":
            print("Good Bye!!")
            break

        elif user_input.lower() == "h":
            show_history()

        else:
            calculate(user_input)


main()
