def kth_small(arr, k):
    arr.sort()
    return arr[k-1]


nums = [7, 10, 4, 3, 20, 15]
print(kth_small(nums, 3))
