class Node:
    def __init__ (self,data):
        self.data=data
        self.next=None
        
def display(head):
    temp=head
    
    while temp:
        print(temp.data, end=" ")
        temp=temp.next
    print("None")
    
    
head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
head.next.next.next=Node(40)

display(head)