import operator

HISTORY_FILE = "history.txt"
MAX_HISTORY = 20

OPERATOR = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
    "%": operator.mod
}


class CalculateError(Exception):
    pass


def clean(number):
    if number.is_integer():
        return int(number)
    return number


def read_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []


def save_history(equation):
    lines = read_history()
    lines.append(equation + "\n")
    lines = lines[-MAX_HISTORY:]

    with open(HISTORY_FILE, "w") as file:
        for line in lines:
            file.write(line)


def show_history():
    lines = read_history()

    if not lines:
        print("There is nothing to show")
        return

    for line in reversed(lines):
        print(line.strip())


def clear_history():
    with open(HISTORY_FILE, "w") as file:
        pass
    print("History cleared!!")


def compute(num1, op, num2):
    if op not in OPERATOR:
        raise CalculateError("Invalid Operator")
    if op in ("/", "%") and num2 == 0:
        raise CalculateError("Can't be divided by zero")
    if op == "**" and num1 == 0 and num2 < 0:
        raise CalculateError("Zero can't be raised to a negative power")
    if op == "**" and num1 < 0 and not num2.is_integer():
        raise CalculateError("Negative number can't have a fractional power")
    return OPERATOR[op](num1, num2)


def main():
    while True:
        text = input(
            "\nEnter calculation (example: 8 + 2) or commands:\n"
            "History (h)\n"
            "Clear (c)\n"
            "Exit (e)\n"
            "Enter your choice: "
        ).strip()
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
                if len(parts) != 3:
                    raise CalculateError("Invalid input. Use format: 8 + 2")

                num1 = float(parts[0])
                op = parts[1]
                num2 = float(parts[2])

                result = clean(compute(num1, op, num2))
                equation = f"{clean(num1)} {op} {clean(num2)} = {result}"

                print("Result:", result)
                save_history(equation)

            except CalculateError as error:
                print(error)
            except ValueError:
                print("Please enter valid numbers")
            except OverflowError:
                print("Result is too large")


main()