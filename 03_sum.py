def array_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total

arr=[2,8,9,10,41]

print("sum:",array_sum(arr))