def remove_dupli(arr):
    seen = set()
    result = []
    for num in arr:
        if num not in seen:
            result.append(num)
            seen.add(num)

    return result

arr = [1,2,2,2,3,4,5,6,7,7,7,8,9,9]
print("without duplicate :", remove_dupli(arr))