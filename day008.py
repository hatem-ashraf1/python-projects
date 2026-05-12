person = {
    "name" :"fares",
    "age": 15
}

print(person)
print(person["name"])
print(person["age"])

person["mobNum"] = "0100254942"

print(person)

print(True and True) # and لازم الاتنين صح 
print(True or False) # or دا او دا 
print(True ^ False ^ True) # xor واحد فيهم بس

print (person.keys())
print (person.values())

person["isMarried"] = True
person["hasKids"] = True

print(person['isMarried'] and person['hasKids'])
print(person['isMarried'] or person['hasKids'])
print(person['isMarried'] ^ person['hasKids'])

person['salary'] = 5000


def bonus(person):
    if person["isMarried"] and person["hasKids"]:
        return person["salary"] +2000
    elif person["isMarried"] or person["hasKids"]:
        return person["salary"] +1000
    else:
        return person["salary"] +500

print(bonus(person))













print(person)