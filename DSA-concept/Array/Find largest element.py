def find_largest(arr):
    largest=arr[0]
    for i in arr:
        if i>largest:
            largest=i
    return largest

arr=[10,21,3,14,43]

print(find_largest(arr))
    