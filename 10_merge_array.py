def merge_sorted(a, b):
    i = j = 0
    merged = []

    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1

    merged.extend(a[i:])
    merged.extend(b[j:])
    return merged
    
a = [1,3,5,6]
b = [2,4,8,9]
print("merged:",merge_sorted(a, b))


