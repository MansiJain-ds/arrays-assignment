def array_equal(a, b):
    return sorted(a) == sorted(b)

a = [1,2,4]
b = [4,2,1]

print(array_equal(a, b))