def max_subar(arr):
    max_sum = arr[0]
    curr = arr[0]
    
    for i in range(1, len(arr)):
        curr = max(arr[i], curr + arr[i])
        max_sum = max(max_sum, curr)
    
    return max_sum


nums = [-2,1,-3,4,-1,2,1,-5,4]
print(max_subar(nums))
