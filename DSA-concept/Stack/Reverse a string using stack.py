def reverse_string(text):
    s=[]
    for n in text:
        s.append(n)
    result = ""
    
    while len(s)>0:
        result+=s.pop()
    return result    

print(reverse_string("hai"))
        
             