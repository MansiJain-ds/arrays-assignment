def all_subar(arr):
    res = []
    
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            res.append(arr[i:j+1])
    
    return res


nums = [1,2,3]
print(all_subar(nums))
