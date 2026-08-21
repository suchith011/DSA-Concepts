def is_palindrome(text):
    s=[]
    for n in text:
        s.append(n)
    result = ""
    
    while len(s)>0:
        result+=s.pop()
    return text == result  

print(is_palindrome("hai")) 
 
