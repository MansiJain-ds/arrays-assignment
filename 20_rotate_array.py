def rotate_left(arr, k):
    n = len(arr)
    k = k % n
    
    return arr[k:] + arr[:k]


nums = [1,2,3,4,5]
print(rotate_left(nums, 2))
