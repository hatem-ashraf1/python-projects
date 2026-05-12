nums = []

for x in range(1, 100000001):
    nums.append(x)
print("THE ARRAY WAS BUILT SUCCESSFULLY!")
def binary_search(arr, val):
    l = 0
    r = len(arr) - 1
    while l <= r:
        mid = (l+r)//2 
        if val == arr[mid]:
            return mid
        elif val > arr[mid]:
            l = mid + 1
        elif val < arr[mid]:
            r = mid - 1
    return -1

index = binary_search(nums, 100000000)
if index == -1:
    print("The element wasn't found :(")
else:
    print(nums[index])
    