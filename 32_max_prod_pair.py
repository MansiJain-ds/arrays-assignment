def max_product_pair(arr):
    arr.sort()
    
    prod1 = arr[0] * arr[1]
    prod2 = arr[-1] * arr[-2]
    
    if prod1 > prod2:
        return (arr[0], arr[1])
    else:
        return (arr[-1], arr[-2])


nums = [-10, -3, 5, 6, -2]
print(max_product_pair(nums))
