

# try:
#     f = open("ahmed.txt", "r")
# except FileNotFoundError:
#     print("File Not Found :(")

# f = open("ahmed.txt", "r")

# print("Bye Bye!")

# f = open("ahmed.txt", 'w')
# f.write("Hello! My name is Osama :)")
# f.close()
# f1 = open("ahmed.txt", 'a')
# f.write("\nI'm 13 years old.")
# f.close()

arr = []

f = open("ahmed.txt", 'w')

# for line in f:
#     arr.append(line)
arr = f.readlines()
print(arr)

f.close()

f2 = open("osama.txt", 'a')
f2.write("\nI love my parents.")
f2.close()