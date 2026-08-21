class Stack:
    def __init__(self):
        self.s=[]
    def push(self,n):
        self.s.append(n)
    def pop(self):
        if not self.s:
            return "stack is empty"
        return self.s.pop()
    def peek(self):
        if not self.s:
            return "stack is empty"
        return self.s[-1]
    def is_empty(self):
        return len(self.s) == 0
    def size(self):
        return len(self.s)

s=Stack()

s.push(5)
s.push(15)
s.push(90)
s.push(100)
print("pop",s.pop())
print("peek",s.peek())
print("empty",s.is_empty())
print("size", s.size())       
        