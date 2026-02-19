def missing_num(arr, n):
    expected_sum = n * (n+1)//2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

arr = [1,2,3,4,6,7,8,9]

n = 9

print(missing_num(arr,n))