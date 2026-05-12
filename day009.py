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
print(x.find("oooooooooo"))
print(x.find("mo"))
print(x.find("ham"))


print(x.index("m")) # don't use it cuz of the ERRORRRRRRRRRRRRRRRRR (USE x.find())
print(x.count("o"))
print(x.replace("ahmed", "osama"))
print(x.startswith("t"))
print(x.endswith(" "))