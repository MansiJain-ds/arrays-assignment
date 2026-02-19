def frequency(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
    return freq 

arr = [1,2,6,2,8,3,3,2,1,4,4]
print("freq:", frequency(arr))