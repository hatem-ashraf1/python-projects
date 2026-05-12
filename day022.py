# storage = ["fifa 2019", "farcry iii" , "ac ii", "farcry iii", "ac ii"]

# print(storage)
# st_list = set(storage)
# storage = list(st_list)
# print(storage)

# # st_list.remove("gta") # error if not exist
# st_list.discard("gta") # no error if not exist

# # st_list.discard("ac ii") 
# # st_list.pop()
# # st_list.clear()
# flash = {"gta", "zoma", "fifa 2019", "ac ii"}
# st_list.update(flash)
# print(st_list)

# # s3 = s1.union(s2) 
# # s3 = s1.intersection(s2) 
# # s3 = s1.difference(s2) 

# s1 = {2,5,9,7,0}
# s2 = {2,5,1,0,8,4}

# print(s1.intersection(s2))

# print(s1.union(s2))


# print(s1.difference(s2))
# print(s2.difference(s1))

# friends = {
#     "ahmed": "swimming",
#     "fouad":"fighting",
#     "mariam":"reading",
#     "salma":"cooking",
#     "lamia":"reading"
# }

# friends["ramy"] = "ch"
# friends["samy"] = "ru"
# friends["lamy"] = "hebrew"
# friends["bedo"] = "it"
# friends["sedo"] = "fr"
# friends["medo"] = "en"

# # print(friends.keys())
# # print(friends.values())
# skills = set(friends.values())

# if len(skills) >= 10:
#     print("You can build the company :)")
# else:
#     print("You can't build the company :(")



library = {
    "sh1":[]
}

sh_id = int(input("Enter the shelf id: "))
items_num = int(input("Enter the number of items to insert: "))


for i in range(items_num):
    item = input("Enter the item: ")
    library[f"sh{sh_id}"].append(item)

print(library)

# unique_set = {}