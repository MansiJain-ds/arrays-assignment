def is_sort(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr [i + 1]:
            return False
    return True 
    
arr = [1,4,8,9]
print ("sorted:", is_sort(arr))
         