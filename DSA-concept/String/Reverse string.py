def reverse_string(a):
    rev=" "
    for i in a:
        rev=i+rev
    return rev
a=("haiii")
print(reverse_string(a))