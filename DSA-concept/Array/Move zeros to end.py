def move_zeros(a):
    b=[]
    for i in a:
        if i!=0:
            b.append(i)
    while len(b)<len(a):
            b.append(0)
            
        
    return b
a=[10,0,5,0,98,0,12]

print(move_zeros(a))