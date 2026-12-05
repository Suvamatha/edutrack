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

def multiplication(num1):
    i = 1
    while(i<= 10):
        mul= num1 * i
        print(num1,"*",i, "=",mul)
        i += 1

def is_odd(num1):
    if num1 % 2== 1:
        print("This is odd number")
    else: 
        print("this is even number")

def is_palindrome(num1):
    reverse = num1[::-1]
    if reverse == num1:
        print("value is palindrome")
    else :
        print("value is not a palindrome")

def main():
    while True:
        choice = input(
            "Enter the calculation for eg(8 + 2) \n "
            "1. to multiplication table \n"
            "2. to identify the odd number \n"
            "3. to check the palindrome \n"
             "e to exit"
            ).strip().lower()
        if choice == "e":
            print("Good Bye")
            break

        elif choice == "1":
            value = input("Enter the value to get the multiplication table")
            if not value:
                print("Please enter the value")
                continue
            
            mul = int(value)
            multiplication(mul)
        
        elif choice == "2":
            value = input("Enter the value to check weathe the odd or even").strip()
            if not value:
                print("Enter the value")
                continue
            num1 = int(value)
            is_odd(num1)

        elif choice == "3":
            value = input("Enter the value to check weather the palindrom or not").strip()
            if not value:
                print("Can't be empty")
                continue
            is_palindrome(value)
            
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


