nums = [1,4,9,3,2,15,7,8,8,6,9,53,5,77,3,48,25,67,2,9,6,72,98,2578,4564,98221,6472273,84237,6516,8569, -9,-5,-1,-99]
evens = []
odds = []


max = nums[0]
min = nums[0]
# max, min, evens, odds 
for i in range (len(nums)):
    if nums[i] > max :
        max = nums[i]
    if nums[i] < min :
        min = nums[i]
    if nums[i]%2==0 :
        evens.append(nums[i])
    else :
        odds.append(nums[i])


print("The max is: ", max)
print("The min is: ", min)

# write the code once ... and call it many times
def printList(nums):
    s = ""
    for i in range(len(nums)): 
        s += str(nums[i]) + " "
    print(s)

printList(nums)
printList(evens)
printList(odds)