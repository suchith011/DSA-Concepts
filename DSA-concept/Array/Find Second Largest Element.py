def second_largest(arr):
    first=arr[0]
    second=arr[0]
    
    for i in arr:
        if i>first:
            second=first
            first=i
        elif i>second and i!=first:
            second=i
    return second
            
arr=[10,802,5,85,45]

print(second_largest(arr))