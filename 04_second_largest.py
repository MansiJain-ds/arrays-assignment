def second_lar(arr):
    first = second = float('-inf')
    for num in arr:
        if num > first:
            second = first 
            first = num
        elif first > num > second:
            second = num
    return second


arr = [10,50,45,80,78,56]

print("second largest", second_lar(arr))