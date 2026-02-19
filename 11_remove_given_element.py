def remove_elem(arr, val):
    result =  []
    for num in arr:
        if num != val:
            result.append(num)
    return result 

arr = [3,2,2,2,4,1,4,5]
val = 2
print(remove_elem(arr, val))