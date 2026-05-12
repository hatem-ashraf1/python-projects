name = input("what is your name? ")
print(f"Hello, {name}! ")
status = input("how do you feel? ")
doc = {
    "cold" : "Take Panadol\n",
    "cough" : "drink lemoned\n",
    "headece" : "sleep for two hours\n",
    "sleepless" : "don't drink coffee\n",
    "sore throat" : "drink mint\n",
}

print(doc[status])

# print values
for x in doc:
    print(doc[x])

# print all values uppercase
for y in doc:
    print(doc[y].upper())