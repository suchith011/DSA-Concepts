class Node:
    def __init__ (self,data):
        self.data=data
        self.next=None
def display(head):
        temp=head
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print("None")
        
def reverse(head):
        prev=None
        current=head
        while current:
            next_node=current.next
            current.next=prev
            prev=current
            current=next_node
        return prev  
    
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

print("Original Linked List:")
display(head)
        
head = reverse(head)

print("Reversed Linked List:")
display(head)
        