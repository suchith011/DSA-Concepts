#Find the indices of two numbers whose sum is equal to the target.

def two_sums (a,t):
    s={}
    for i in range(len(a)):
        out=t-a[i]
        
        if out in s:
            return[s[out],i]
        s[a[i]]=i
    return []


print(two_sums([10,5,20,5],15))
