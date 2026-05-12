storage = ["fifa 2019", "farcry iii" , "ac ii", "farcry iii", "ac ii"]

print(storage)
st_list = set(storage)
storage = list(st_list)
print(storage)

# st_list.remove("gta") # error if not exist
st_list.discard("gta") # no error if not exist

# st_list.discard("ac ii") 
# st_list.pop()
# st_list.clear()
flash = {"gta", "zoma", "fifa 2019", "ac ii"}
st_list.update(flash)
print(st_list)

# s3 = s1.union(s2) 
# s3 = s1.intersection(s2) 
# s3 = s1.difference(s2) 

