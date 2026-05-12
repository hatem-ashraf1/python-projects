# x=15
# y=17
# if y>x:
#     print ("hello")

# name = input("what's your name ?\n")
# age = int(input("how old are you ?\n"))
# print("hello, " + name +"!")
# if age >= 18 :
#     print("this movie is averable for you (:")
# else :
#     print("this movie is not averable for you ):")


def takeMark():
    mark = float(input("what is your mark?\n")) 
    if 0<=mark<=100:
        if mark >=90 and mark<=100 :
            print("you got A")
        elif mark >=80 and mark<90:
            print("you got B")
        elif mark >=70 and mark<80:
            print("you got C")
        elif mark >=60 and mark<70:
            print("you got D")
        elif mark >=50 and mark<60:
            print("you got F")
        else :
            print("you failed ):")
    else:
        print("Invalid mark ! please try again")

takeMark()
while(True):
    ch = input("Want to continue? y/n\n") #ch = character
    if ch == 'n':
        break
    if ch !='y':
        print("Invalid Option :(")
        continue
    takeMark()