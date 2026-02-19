def find_duplicate(arr):
    seen = set()
    duplicate = set()

    for num in arr:
        if num in seen:
            duplicate.add(num)
        else:
            seen.add(num)
    return list(duplicate)


arr = [1,2,3,2,4,1,5,5,5]
print(find_duplicate(arr))