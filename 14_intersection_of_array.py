def intersection(a, b):
    result = []
    set_b = set(b)

    for num in a:
        if num in set_b:
            result.append(num)
    
    return list(set(result))

a = [1,2,3,4]
b = [2,4,6,8,10]
print(intersection(a, b))