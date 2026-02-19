def first_missing_positive(arr):
    s = set(arr)
    
    i = 1
    while True:
        if i not in s:
            return i
        i += 1


nums = [3,4,-1,1]
print(first_missing_positive(nums))
