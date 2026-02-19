def rotate_right(arr, k):
    k %= len(arr)
    return arr[-k:] + arr[:-k]


arr = [2,5,8,9,1]

print("rotate right:", rotate_right(arr,1))
