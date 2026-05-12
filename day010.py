x = "ahmed"
# print(x)

for i in range (5):
    print(x[4-i])


print(x[5:1:-1])

print(len(x))

x = "mohamed  ooooooooo    ahmed               "

# print(x.strip())
# print(x.lstrip())
# print(x.rstrip())

print(x.upper()) # all capital
print(x.lower()) # all small
print(x.title()) # every word, first letter capital
print(x.capitalize()) # onlyyyyyyyyyyyy the first letter in the sentence

y = x.swapcase()
print(y)
print(y.swapcase())
# oooooooooooooo
print(x.find("ooooooooo"))
print(x.find("mo"))
print(x.find("ham"))


print(x.index("m")) # don't use it cuz of the ERRORRRRRRRRRRRRRRRRR (USE x.find())
print(x.count("o"))
print(x.replace("ahmed", "osama"))
print(x.startswith("t"))
print(x.endswith(" "))


s = "I'm Hatem"
print(s.swapcase())
# print(s.swapcase().find("I") == -1)

print(5 == 5)
print(5 != 5)
print(5 >= 5)
print(5 <= 5)
print(5 > 5)
print(5 < 5)

st = input("enter a string: ")
sub = input("enter a substring: ")

if st.find(sub) == -1 :
    print(" doesn't exist")
else:
    print(" exist ")



#take from the user a string and a substring and replace it with another string
st = input("enter a string: ")
sub = input("enter a substring: ")
newSub = input("enter a new substring: ")

# Write the rest of the code Here .......




x = 13 
print(x ** 3)