def equilibrium_index(arr):
    total = sum(arr)
    left_sum = 0
    
    for i in range(len(arr)):
        total -= arr[i]
        
        if left_sum == total:
            return i
        
        left_sum += arr[i]
    
    return -1


nums = [1,3,5,2,2]
print(equilibrium_index(nums))
