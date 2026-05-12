# def printHello(numper):
#     for y in range(numper):
#         print("hello")
#         print(y)
#     print("thank you :)")
# printHello(200)

# def Print(numper):
#     for w in range(numper):
#         print("I am donkey")
# Print(61)

######This is so good :) #######
def printMessage(mess,num):
    for m in range(num):
        print(mess)
# printMessage("graet",50)

#########This is so BAD :( #####
# for m in range(100):
#     print("Hello")
# for m in range(10):
#     print("thank you")
# for m in range(1000):
#     print("great")
# for m in range(10000):
#     print("bye")
# for m in range(1010):
#     print("child")
# for m in range(1040):
#     print("mafeesh")
# for m in range(1030):
#     print("definition")

def takeFromuser():
    message=input("message: ")
    number=int(input("number: "))
    printMessage(message,number)
# takeFromuser()


## The next time :) ##
while(True):
    ch = input("Want to continue? y/n\n") #ch = character
    if ch == 'n':
        break
    if ch !='y':
        print("Invalid Option :(")
        continue
    takeFromuser()
