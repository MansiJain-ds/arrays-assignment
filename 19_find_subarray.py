def subarray_sum(arr, target):
    left = 0
    curr = 0
    
    for right in range(len(arr)):
        curr += arr[right]
        
        while curr > target and left <= right:
            curr -= arr[left]
            left += 1
        
        if curr == target:
            return (left, right)
    
    return -1


nums = [1, 2, 3, 7, 5]
print(subarray_sum(nums, 12))
