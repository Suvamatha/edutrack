current_blnc = 1000
while True:
    print("Welcom to ATM simulator  please choose what you want to do here? \n 1. Check thir current balance \n 2. Deposite Money \n 3. Withdraw Money \n 4. Exit")
    inputs = int(input("Enter your choice"))
    if(inputs == 1):
        print(current_blnc)
    elif(inputs == 2):
        a = int(input("Enter the amout you want to deposite"))
        if(a>0):
            print("Deposite sucessfull!")
            current_blnc+= a
            print("your current balance is: Rs", current_blnc)
        else:
            print("please enter a valid amount!")
        
    elif(inputs == 3):
        b = int(input("Enter the amount to withdraw"))
        if(b<=current_blnc and b > 0):
            print("withdraw sucessfull!!")
            current_blnc-= b
            print("your current balance is: Rs", current_blnc)
        else:
            print("insufficient balance")
    elif(inputs == 4):
        print("Thank You for visiting us!!")
        break

    else: 
        print("Please choose the correct options")
        

        


