# switch case ==> بتبدل

# match 1-->sunday 2--> monday 3---> thursday 4---> wednesday


# day = int(input("Enter a number: "))

# match day:
#     case 1:
#         print("Sunday")
#     case 2:
#         print("monday")
#     case 3:
#         print("tuesday")
#     case 4:
#         print("wednesday")
#     case 5:
#         print("thursday")
#     case 6:
#         print("friday")
#     case 7:
#         print("Saturday")
#     case _:
#         print("invalid num")


########################################Calculator########################

# a = int(input("enter the first number: "))
# b = int(input("enter the cecond number: "))
# op = input("+,-,*,/,**: ")

# match op:
#     case "+":
#         print(a+b)
#     case "-":
#         print(a-b)
#     case "*":
#         print(a*b)
#     case "/":
#         print(a/b)
#     case "**":
#         print(a**b)

balance = float(input("Enter your balance: "))


while True:
    op = int(input("1- Deposit\n2- Withdraw\n3- Get Balance\n4- Exit\n"))
    match op:
        case 1:
            amount = float(input("Enter the amount to deposit: "))
            balance = balance + amount
        case 2: 
            amount = float(input("Enter the amount to withdraw: "))
            if amount < balance:
                balance = balance - amount
            else: 
                print("You can't withdraw :(\n")
        case 3: 
            print(f"################# Balance: {balance} ###############")  
        case 4:
            break  


print("Thank you for using our services :)")