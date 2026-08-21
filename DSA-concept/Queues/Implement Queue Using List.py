class Queue:
    def __init__(self):
       self.queue=[]
    def enqueue(self,n):
        self.queue.append(n)
    def dequeue(self):
        if not self.queue:
            return "empty queue"
        return self.queue.pop()
    def front(self):
        if not self.queue:
            return "empty queue"
        return self.queue[0]
    def rear(self):
        if not self.queue:
            return "empty queue"
        return self.queue[-1]
    def size(self):
        return len(self.queue)
q=Queue()
q.enqueue(10)
q.enqueue(50)
q.enqueue(30)

print("dequeue",q.dequeue())
print("front",q.front())
print("rear",q.rear())
print("size",q.size())              