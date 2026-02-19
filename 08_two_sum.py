def two_sum(arr, target):
    seen = set()
    for num in arr:
        if target - num in seen:
            return True
        seen.add(num)
    return False

arr=[2,7,11,15,14,31]
print("pair exist:", two_sum(arr,9))